import cv2
import numpy as np
from ultralytics import YOLO
from utils_angle import calculate_angle, get_joint_coordinates
from voice_alert import TextToSpeechManager

def main():
    print("Loading YOLO11-Pose model on CPU...")
    model = YOLO("yolo11n-pose.pt")
    tts = TextToSpeechManager()

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    rep_counter = 0
    stage = None
    form_status = "Ready"

    # COCO Keypoint IDs
    NOSE, LEFT_SHOULDER, RIGHT_SHOULDER = 0, 5, 6
    LEFT_ELBOW, RIGHT_ELBOW = 7, 8
    LEFT_WRIST, RIGHT_WRIST = 9, 10
    LEFT_HIP, RIGHT_HIP = 11, 12
    LEFT_KNEE, RIGHT_KNEE = 13, 14
    LEFT_ANKLE, RIGHT_ANKLE = 15, 16

    tts.speak("System initialized. Step back for squat tracking.")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame, stream=True, device='cpu', verbose=False)

        for r in results:
            annotated_frame = r.plot()  # Base skeleton drawing

            if r.keypoints is not None and len(r.keypoints.data) > 0:
                kpts = r.keypoints.data[0]

                hip = get_joint_coordinates(kpts, LEFT_HIP)
                knee = get_joint_coordinates(kpts, LEFT_KNEE)
                ankle = get_joint_coordinates(kpts, LEFT_ANKLE)
                shoulder = get_joint_coordinates(kpts, LEFT_SHOULDER)

                # --- 1. FULL BODY SQUAT LOGIC (Requires Hip, Knee, Ankle) ---
                if hip and knee and ankle:
                    knee_angle = calculate_angle(hip, knee, ankle)

                    # Repetition Counting
                    if knee_angle > 160:
                        stage = "up"
                        form_status = "Good Form"
                    elif knee_angle < 100 and stage == "up":
                        stage = "down"
                        rep_counter += 1
                        tts.speak(f"Rep {rep_counter}")

                    # Form Check
                    if knee_angle < 50:
                        form_status = "Warning: Too Deep!"
                        tts.speak("Don't go too deep!")

                    # Angle Overlay on Knee
                    cv2.putText(
                        annotated_frame, f"Knee: {int(knee_angle)}deg",
                        (int(knee[0]) + 15, int(knee[1])),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2
                    )

                # --- 2. CLOSE-UP / UPPER BODY POSTURE CHECK ---
                elif shoulder and hip:
                    form_status = "Step back for full rep count"

                # --- 3. ALWAYS-ON TOP DASHBOARD BANNER ---
                cv2.rectangle(annotated_frame, (0, 0), (500, 85), (0, 0, 0), -1)
                cv2.putText(
                    annotated_frame, f"REPS: {rep_counter}", (20, 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 0), 3
                )
                
                status_color = (0, 255, 0) if "Good" in form_status or "Ready" in form_status else (0, 165, 255)
                cv2.putText(
                    annotated_frame, f"STATUS: {form_status}", (20, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, status_color, 2
                )

        cv2.imshow("Edge-AI Ergonomics Corrector", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()