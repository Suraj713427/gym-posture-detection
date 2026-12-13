# COCO Keypoint Map Reference:
# 0: Nose, 5: L_Shoulder, 6: R_Shoulder, 7: L_Elbow, 8: R_Elbow, 9: L_Wrist, 10: R_Wrist
# 11: L_Hip, 12: R_Hip, 13: L_Knee, 14: R_Knee, 15: L_Ankle, 16: R_Ankle

EXERCISE_CONFIG = {
    # -------------------------------------------------------------------------
    # 1. CARDIO & ABS DAY
    # -------------------------------------------------------------------------
    "Cardio & Abs": {
        "jumping_jacks": {
            "display_name": "Jumping Jacks",
            "joints": {"a": 7, "b": 5, "c": 11},  # Elbow-Shoulder-Hip
            "tutorial_url": "https://www.youtube.com/watch?v=iSSAk4Xo8ew",
            "min_safe_angle": 45,
            "posture_rules": [
                "Extend arms overhead in a complete fluid arc.",
                "Land softly on the balls of your feet to protect knees.",
                "Keep a consistent rhythm and breathe steadily."
            ],
            "warning_msg": "Incomplete overhead arm reach!"
        },
        "high_knees": {
            "display_name": "High Knees",
            "joints": {"a": 5, "b": 11, "c": 13},  # Shoulder-Hip-Knee
            "tutorial_url": "https://www.youtube.com/watch?v=ZZZoO-fM024",
            "min_safe_angle": 75,
            "posture_rules": [
                "Drive knees up towards hip height explosively.",
                "Maintain an upright torso without leaning backward.",
                "Pump your arms in opposition to your legs."
            ],
            "warning_msg": "Low knee drive height!"
        },
        "mountain_climbers": {
            "display_name": "Mountain Climbers",
            "joints": {"a": 5, "b": 11, "c": 13},  # Shoulder-Hip-Knee
            "tutorial_url": "https://www.youtube.com/watch?v=nmwgirgXLYM",
            "min_safe_angle": 70,
            "posture_rules": [
                "Maintain a strong plank position with wrists under shoulders.",
                "Drive knees towards chest rapidly without sagging hips.",
                "Keep core tight throughout movement."
            ],
            "warning_msg": "Hips sagging or knee drive too low!"
        },
        "crunches": {
            "display_name": "Abdominal Crunches",
            "joints": {"a": 5, "b": 11, "c": 13},  # Shoulder-Hip-Knee
            "tutorial_url": "https://www.youtube.com/watch?v=5ER5Of4MOPI",
            "min_safe_angle": 80,
            "posture_rules": [
                "Contract abdominals to lift shoulder blades off ground.",
                "Avoid pulling on neck with your hands.",
                "Exhale on contraction at the top."
            ],
            "warning_msg": "Neck strain or improper flexion!"
        },
        "burpees": {
            "display_name": "Full Body Burpees",
            "joints": {"a": 5, "b": 7, "c": 9},  # Shoulder-Elbow-Wrist
            "tutorial_url": "https://www.youtube.com/watch?v=dZgVxmf6jkA",
            "min_safe_angle": 60,
            "posture_rules": [
                "Drop smoothly into plank position.",
                "Lower chest to floor before jumping feet forward.",
                "Jump explosively overhead."
            ],
            "warning_msg": "Improper push-up depth in burpee!"
        }
    },

    # -------------------------------------------------------------------------
    # 2. CHEST DAY
    # -------------------------------------------------------------------------
    "Chest Day": {
        "pushups": {
            "display_name": "Standard Flat Push-Ups",
            "joints": {"a": 5, "b": 7, "c": 9},  # Shoulder-Elbow-Wrist
            "tutorial_url": "https://www.youtube.com/watch?v=IODxDxX7oi4",
            "min_safe_angle": 65,
            "posture_rules": [
                "Maintain a rigid plank position from head to heels.",
                "Lower until chest almost touches the floor.",
                "Avoid flaring elbows excessively wide."
            ],
            "warning_msg": "Warning: Chest dropping too low!"
        },
        "incline_pushups": {
            "display_name": "Incline Push-Ups",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=Z0bRiVhnO8Q",
            "min_safe_angle": 70,
            "posture_rules": [
                "Hands placed firmly on elevated bench or surface.",
                "Keep body straight while lowering chest to edge.",
                "Press up through palms."
            ],
            "warning_msg": "Elbow strain or excessive depth!"
        },
        "decline_pushups": {
            "display_name": "Decline Push-Ups",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=SKPab2YC8BE",
            "min_safe_angle": 60,
            "posture_rules": [
                "Feet elevated on bench with hands on ground.",
                "Lower upper chest down toward floor under control.",
                "Keep core braced to prevent lower back arching."
            ],
            "warning_msg": "Warning: Shoulder over-flexion!"
        },
        "dumbbell_chest_press": {
            "display_name": "Dumbbell Bench Press",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=VmB1G1K7v94",
            "min_safe_angle": 70,
            "posture_rules": [
                "Lower dumbbells until upper arms are parallel to floor.",
                "Press weight straight up over middle chest.",
                "Keep feet planted firmly on the ground."
            ],
            "warning_msg": "Dipping dumbbells too low!"
        },
        "chest_flyes": {
            "display_name": "Dumbbell Chest Flyes",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=eozdVDA78K0",
            "min_safe_angle": 120,
            "posture_rules": [
                "Maintain a slight bend in elbows throughout movement.",
                "Lower arms wide until gentle stretch in chest is felt.",
                "Squeeze chest at the top position."
            ],
            "warning_msg": "Excessive shoulder hyperextension!"
        }
    },

    # -------------------------------------------------------------------------
    # 3. BACK DAY
    # -------------------------------------------------------------------------
    "Back Day": {
        "lat_pulldown": {
            "display_name": "Lat Pulldown / Pull-ups",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=CAwf7n6Luuc",
            "min_safe_angle": 50,
            "posture_rules": [
                "Pull bar down towards upper chest while leaning back slightly.",
                "Drive elbows down and inward to contract lats.",
                "Avoid swinging back excessively."
            ],
            "warning_msg": "Over-extending arms or improper pull!"
        },
        "bent_over_row": {
            "display_name": "Dumbbell / Barbell Bent-Over Rows",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=VKFeB7st830",
            "min_safe_angle": 60,
            "posture_rules": [
                "Hinge at hips with flat neutral spine.",
                "Pull weights toward belly button leading with elbows.",
                "Keep knees slightly bent for stability."
            ],
            "warning_msg": "Rounding back or swinging torso!"
        },
        "single_arm_row": {
            "display_name": "Single-Arm Dumbbell Row",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=pYcpY20QaE8",
            "min_safe_angle": 60,
            "posture_rules": [
                "Support knee and hand on bench.",
                "Pull dumbbell straight up to hip height.",
                "Avoid rotating torso at top of movement."
            ],
            "warning_msg": "Over-rotating upper spine!"
        },
        "superman_hold": {
            "display_name": "Prone Superman Holds",
            "joints": {"a": 5, "b": 11, "c": 13},
            "tutorial_url": "https://www.youtube.com/watch?v=z6pjC46gB7I",
            "min_safe_angle": 150,
            "posture_rules": [
                "Lie face down and lift chest and thighs simultaneously.",
                "Squeeze glutes and lower back muscles.",
                "Keep neck in neutral position with gaze down."
            ],
            "warning_msg": "Hyperextending neck or low lift!"
        },
        "inverted_rows": {
            "display_name": "Inverted Australian Rows",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=hXTc1mDnC5c",
            "min_safe_angle": 60,
            "posture_rules": [
                "Hang beneath waist-high bar with straight body plank.",
                "Pull chest up to touch the bar.",
                "Lower under control without sagging hips."
            ],
            "warning_msg": "Hips sagging or incomplete pull!"
        }
    },

    # -------------------------------------------------------------------------
    # 4. SHOULDER DAY
    # -------------------------------------------------------------------------
    "Shoulder Day": {
        "overhead_press": {
            "display_name": "Dumbbell Overhead Shoulder Press",
            "joints": {"a": 11, "b": 5, "c": 7},  # Hip-Shoulder-Elbow
            "tutorial_url": "https://www.youtube.com/watch?v=qEwKCR5JCog",
            "min_safe_angle": 75,
            "posture_rules": [
                "Press weights directly overhead without excessive lower-back arching.",
                "Keep core fully braced.",
                "Lower dumbbells under control until elbows reach ~90 degrees."
            ],
            "warning_msg": "Shoulder over-extension or back arch!"
        },
        "lateral_raises": {
            "display_name": "Dumbbell Lateral Raises",
            "joints": {"a": 11, "b": 5, "c": 7},
            "tutorial_url": "https://www.youtube.com/watch?v=3VcKaXpzqRo",
            "min_safe_angle": 80,
            "posture_rules": [
                "Raise dumbbells out to sides until parallel with floor.",
                "Slight bend in elbows throughout movement.",
                "Control the descent without dropping weights."
            ],
            "warning_msg": "Raising above shoulder plane!"
        },
        "front_raises": {
            "display_name": "Dumbbell Front Raises",
            "joints": {"a": 11, "b": 5, "c": 7},
            "tutorial_url": "https://www.youtube.com/watch?v=-t7fuZ0KhDA",
            "min_safe_angle": 80,
            "posture_rules": [
                "Raise dumbbell straight in front to shoulder height.",
                "Keep core still and avoid leaning back.",
                "Lower weight slowly."
            ],
            "warning_msg": "Swinging hips or over-raising!"
        },
        "face_pulls": {
            "display_name": "Cable / Band Face Pulls",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=0Po47vvj9g4",
            "min_safe_angle": 60,
            "posture_rules": [
                "Pull handles directly towards eye level.",
                "Separate hands apart at rear of movement.",
                "Focus on squeezing rear deltoids."
            ],
            "warning_msg": "Elbows dropping too low!"
        },
        "arnold_press": {
            "display_name": "Seated Arnold Press",
            "joints": {"a": 11, "b": 5, "c": 7},
            "tutorial_url": "https://www.youtube.com/watch?v=6Z15_WdXmVw",
            "min_safe_angle": 70,
            "posture_rules": [
                "Start palms facing chest, rotate outward as you press up.",
                "Finish overhead with palms facing forward.",
                "Maintain flat back against bench."
            ],
            "warning_msg": "Incomplete rotation or elbow drop!"
        }
    },

    # -------------------------------------------------------------------------
    # 5. LEG DAY
    # -------------------------------------------------------------------------
    "Leg Day": {
        "squats": {
            "display_name": "Barbell / Bodyweight Squats",
            "joints": {"a": 11, "b": 13, "c": 15},  # Hip-Knee-Ankle
            "tutorial_url": "https://www.youtube.com/watch?v=gcNh17Ckjgg",
            "min_safe_angle": 55,
            "posture_rules": [
                "Keep chest upright and maintain neutral spine.",
                "Ensure knees track over toes without caving inward.",
                "Lower until thighs are parallel to ground."
            ],
            "warning_msg": "Warning: Squatting too deep!"
        },
        "lunges": {
            "display_name": "Forward / Walking Lunges",
            "joints": {"a": 11, "b": 13, "c": 15},
            "tutorial_url": "https://www.youtube.com/watch?v=QOVaHwm-Q6U",
            "min_safe_angle": 80,
            "posture_rules": [
                "Step forward and lower back knee down towards ground.",
                "Keep front knee directly over ankle.",
                "Maintain upright torso posture."
            ],
            "warning_msg": "Front knee extending past toes!"
        },
        "sumo_squats": {
            "display_name": "Wide Stance Sumo Squats",
            "joints": {"a": 11, "b": 13, "c": 15},
            "tutorial_url": "https://www.youtube.com/watch?v=9ZuD8-p5A1c",
            "min_safe_angle": 60,
            "posture_rules": [
                "Take wide stance with toes pointed outward at 45 degrees.",
                "Push hips back and drive knees outward.",
                "Squeeze glutes at top position."
            ],
            "warning_msg": "Knees collapsing inward!"
        },
        "romanian_deadlift": {
            "display_name": "Dumbbell Romanian Deadlift (RDL)",
            "joints": {"a": 5, "b": 11, "c": 13},  # Shoulder-Hip-Knee
            "tutorial_url": "https://www.youtube.com/watch?v=JCXUYuzwA68",
            "min_safe_angle": 80,
            "posture_rules": [
                "Hinge at hips pushing glutes backward.",
                "Keep slight soft bend in knees and flat back.",
                "Lower weights along shins until hamstring stretch."
            ],
            "warning_msg": "Rounding spine during hinge!"
        },
        "calf_raises": {
            "display_name": "Standing Calf Raises",
            "joints": {"a": 11, "b": 13, "c": 15},
            "tutorial_url": "https://www.youtube.com/watch?v=-M4-G8p8fmc",
            "min_safe_angle": 150,
            "posture_rules": [
                "Press up onto balls of feet as high as possible.",
                "Pause briefly at peak contraction.",
                "Lower heels slowly below ground level if elevated."
            ],
            "warning_msg": "Incomplete contraction range!"
        }
    },

    # -------------------------------------------------------------------------
    # 6. ARMS DAY
    # -------------------------------------------------------------------------
    "Arms Day": {
        "bicep_curls": {
            "display_name": "Dumbbell Bicep Curls",
            "joints": {"a": 5, "b": 7, "c": 9},  # Shoulder-Elbow-Wrist
            "tutorial_url": "https://www.youtube.com/watch?v=ykJmrZ5v0Oo",
            "min_safe_angle": 35,
            "posture_rules": [
                "Keep elbows pinned firmly to your sides.",
                "Avoid swinging lower back or using momentum.",
                "Squeeze bicep at peak contraction."
            ],
            "warning_msg": "Excessive arm swing or partial movement!"
        },
        "hammer_curls": {
            "display_name": "Dumbbell Hammer Curls",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=zC3nLlEvin4",
            "min_safe_angle": 40,
            "posture_rules": [
                "Maintain neutral grip (palms facing each other).",
                "Curl weight up towards shoulder keeping elbow fixed.",
                "Lower under control."
            ],
            "warning_msg": "Elbow moving forward out of position!"
        },
        "tricep_dips": {
            "display_name": "Bench Tricep Dips",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=0326dy_-CzM",
            "min_safe_angle": 75,
            "posture_rules": [
                "Keep hips close to edge of bench/chair.",
                "Lower body until upper arms are parallel to floor.",
                "Press through palms to lockout at top."
            ],
            "warning_msg": "Dipping too low / shoulder strain!"
        },
        "tricep_kickbacks": {
            "display_name": "Dumbbell Tricep Kickbacks",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=6SS6KTlb3NE",
            "min_safe_angle": 130,
            "posture_rules": [
                "Hinge at waist with upper arm parallel to torso.",
                "Extend arm straight back until fully locked out.",
                "Keep upper arm still throughout movement."
            ],
            "warning_msg": "Dropping upper arm height!"
        },
        "concentration_curls": {
            "display_name": "Seated Concentration Curls",
            "joints": {"a": 5, "b": 7, "c": 9},
            "tutorial_url": "https://www.youtube.com/watch?v=Jvj2wV0vOYU",
            "min_safe_angle": 35,
            "posture_rules": [
                "Rest tricep against inner thigh.",
                "Curl weight up towards chest without lifting elbow.",
                "Lower under strict control."
            ],
            "warning_msg": "Lifting elbow off inner thigh!"
        }
    }
}