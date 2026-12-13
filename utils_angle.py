import math

def calculate_angle(a, b, c):
    """
    Calculates the 2D angle (in degrees) at vertex point B given three points: A, B, and C.
    a, b, c = [x, y] coordinates
    """
    radians = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])
    angle = abs(radians * 180.0 / math.pi)
    
    if angle > 180.0:
        angle = 360.0 - angle
        
    return angle


def get_joint_coordinates(keypoints, joint_id):
    """
    Extracts (x, y) coordinates for a given keypoint ID from YOLO keypoints tensor.
    Returns (x, y) as floats, or None if confidence is too low.
    """
    # keypoints shape for 1 person: (17, 3) where columns are [x, y, confidence]
    joint = keypoints[joint_id]
    x, y, conf = float(joint[0]), float(joint[1]), float(joint[2])
    
    if conf > 0.5:  # Only return if detection confidence is above 50%
        return [x, y]
    return None