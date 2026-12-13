**AI Gym Posture Coach & Real-Time Form Analyzer**

A real-time computer vision fitness application powered by **YOLOv11-Pose**, **OpenCV**, and **Streamlit** that tracks body keypoints, calculates joint angles, evaluates exercise posture, and delivers instant **voice feedback** to prevent injuries and improve workout form.

---

**Key Features**

* **Real-Time Pose Estimation:** Uses `yolo11n-pose.pt` to detect body keypoints from a live webcam feed with low latency.
* **Biomechanical Angle Analysis:** Calculates joint angles in real time (`utils_angle.py`) and compares them against target exercise ranges (`exercise_config.py`).
* **Instant Voice Alerts:** Provides hands-free audio cues (`voice_alert.py`) to correct posture mid-set without looking away from your form.
* **Interactive Streamlit Dashboard:** Clean web interface (`app_streamlit.py`) for selecting exercises, viewing live pose overlays, and monitoring rep form.
* **Desktop Packaging Ready:** Includes PyInstaller `.spec` files to bundle the application as a standalone Windows executable.

---

**System Pipeline**

* **Input:** Live webcam feed captures the user performing exercises.
* **Pose Detection:** YOLOv11-Pose extracts 17 human body keypoints per frame.
* **Form Evaluation:** `utils_angle.py` computes joint angles and checks them against rules in `exercise_config.py`.
* **Feedback:**
  * Renders live skeleton overlays and posture status on the Streamlit UI.
  * Triggers real-time audio corrections through `voice_alert.py`.

---

**Project Structure**

* `app_streamlit.py` — Interactive Streamlit web interface and live camera view
* `main.py` — Core pose detection and posture evaluation logic
* `run_app.py` — Application entry point and launcher
* `exercise_config.py` — Exercise definitions, keypoint mappings, and angle thresholds
* `utils_angle.py` — Mathematical utilities for computing joint angles
* `voice_alert.py` — Text-to-speech engine for real-time audio form cues
* `yolo11n-pose.pt` — Pretrained YOLOv11 Nano pose estimation model weights
* `requirements.txt` — Python dependencies
* `GYM-Posture-Coach.spec` & `GYM-Posture-Coach-UI.spec` — PyInstaller build configurations

---


  git clone [https://github.com/Suraj713427/gym-posture-detection.git](https://github.com/Suraj713427/gym-posture-detection.git)
  cd gym-posture-detection
