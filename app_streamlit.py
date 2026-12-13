import cv2
import streamlit as st
from ultralytics import YOLO
from exercise_config import EXERCISE_CONFIG
from utils_angle import calculate_angle, get_joint_coordinates
from voice_alert import TextToSpeechManager

# 1. Page Configuration
st.set_page_config(
    page_title="Gym Posture Coach", 
    layout="wide", 
    page_icon="🏋️‍♂️"
)

# 2. Premium Professional Glassmorphism CSS & Dark Gym Aesthetic
st.markdown("""
    <style>
    /* Dark Obsidian Background */
    .stApp {
        background: radial-gradient(circle at 50% 10%, #1a0203 0%, #090c10 80%) !important;
        color: #f8fafc !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }

    /* Subtle Grid Background Animation */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100vw; height: 100vh;
        background-image: 
            linear-gradient(rgba(230, 0, 0, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(230, 0, 0, 0.05) 1px, transparent 1px);
        background-size: 36px 36px;
        z-index: 0;
        pointer-events: none;
    }

    /* Top Navigation Header Banner */
    .top-header-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: linear-gradient(135deg, rgba(25, 30, 42, 0.85) 0%, rgba(15, 18, 25, 0.95) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-bottom: 3px solid #e60000;
        border-radius: 12px;
        padding: 16px 28px;
        margin-bottom: 25px;
        box-shadow: 0 10px 30px rgba(230, 0, 0, 0.25);
        backdrop-filter: blur(12px);
    }
    .header-left {
        display: flex;
        flex-direction: column;
    }
    .header-badge {
        color: #ffd700;
        font-size: 0.75rem;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 2px;
    }
    .header-title {
        color: #ffffff;
        font-size: 1.6rem;
        font-weight: 900;
        letter-spacing: 0.5px;
        margin: 0;
    }
    .header-subtitle {
        color: #00f2fe;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    
    /* Instagram Gradient Pill Button */
    .insta-top-btn {
        display: inline-flex;
        align-items: center;
        gap: 10px;
        background: linear-gradient(45deg, #f09433, #e6683c, #dc2743, #cc2366, #bc1888);
        color: #ffffff !important;
        padding: 10px 20px;
        border-radius: 30px;
        text-decoration: none !important;
        font-weight: 700;
        font-size: 0.9rem;
        box-shadow: 0 4px 20px rgba(220, 39, 67, 0.4);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .insta-top-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(220, 39, 67, 0.7);
    }

    /* Glassmorphism Sidebar Controls */
    section[data-testid="stSidebar"] {
        background-color: rgba(12, 16, 24, 0.92) !important;
        border-right: 2px solid #ff1a1a !important;
        backdrop-filter: blur(10px);
    }

    /* --- CUSTOM GREEN & RED SIDEBAR BUTTON STYLES --- */
    /* Target Primary (START) Button -> Vibrant Green */
    section[data-testid="stSidebar"] button[kind="primary"] {
        background: linear-gradient(135deg, #00c853 0%, #1b5e20 100%) !important;
        color: #ffffff !important;
        border: 1px solid #00e676 !important;
        font-weight: 800 !important;
        letter-spacing: 1px !important;
        box-shadow: 0 4px 15px rgba(0, 200, 83, 0.4) !important;
        transition: all 0.2s ease-in-out !important;
    }
    section[data-testid="stSidebar"] button[kind="primary"]:hover {
        background: linear-gradient(135deg, #00e676 0%, #00c853 100%) !important;
        box-shadow: 0 6px 20px rgba(0, 230, 118, 0.7) !important;
        transform: translateY(-2px) !important;
    }

    /* Target Secondary (STOP) Button -> Crimson Red */
    section[data-testid="stSidebar"] button[kind="secondary"] {
        background: linear-gradient(135deg, #d50000 0%, #880e4f 100%) !important;
        color: #ffffff !important;
        border: 1px solid #ff1744 !important;
        font-weight: 800 !important;
        letter-spacing: 1px !important;
        box-shadow: 0 4px 15px rgba(213, 0, 0, 0.4) !important;
        transition: all 0.2s ease-in-out !important;
    }
    section[data-testid="stSidebar"] button[kind="secondary"]:hover {
        background: linear-gradient(135deg, #ff1744 0%, #d50000 100%) !important;
        box-shadow: 0 6px 20px rgba(255, 23, 68, 0.7) !important;
        transform: translateY(-2px) !important;
    }

    /* Streamlit Tab Custom Styling */
    button[data-baseweb="tab"] {
        color: #94a3b8 !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        background-color: rgba(18, 24, 36, 0.6) !important;
        border-radius: 8px 8px 0 0 !important;
        padding: 12px 24px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    button[aria-selected="true"] {
        color: #00f2fe !important;
        border-bottom: 3px solid #00f2fe !important;
        background-color: rgba(0, 242, 254, 0.12) !important;
        text-shadow: 0 0 12px rgba(0, 242, 254, 0.5) !important;
    }

    /* Metrics & Status Cards */
    .status-good {
        background-color: rgba(34, 197, 94, 0.18);
        border: 2px solid #22c55e;
        color: #4ade80 !important;
        padding: 18px;
        border-radius: 12px;
        font-weight: 800;
        text-align: center;
        font-size: 1.3rem;
        box-shadow: 0 0 20px rgba(34, 197, 94, 0.25);
    }
    .status-bad {
        background-color: rgba(230, 0, 0, 0.28);
        border: 2px solid #e60000;
        color: #ff4d4d !important;
        padding: 18px;
        border-radius: 12px;
        font-weight: 800;
        text-align: center;
        font-size: 1.3rem;
        box-shadow: 0 0 25px rgba(230, 0, 0, 0.4);
    }
    .rule-card {
        background: rgba(22, 28, 42, 0.85);
        border-left: 4px solid #ffd700;
        padding: 14px;
        border-radius: 8px;
        margin-bottom: 12px;
        color: #f8fafc !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }

    /* Universal Text High Visibility Overrides */
    h1, h2, h3, h4, h5, h6, label, p, span, .stMarkdown {
        color: #ffffff !important;
    }
    div[data-baseweb="select"] > div {
        background-color: #1a2233 !important;
        color: #ffffff !important;
        border: 1px solid #38bdf8 !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- TOP NAVIGATION HEADER BAR ---
st.markdown("""
    <div class="top-header-bar">
        <div class="header-left">
            <div class="header-badge">⚡ INVENTOR & DEVELOPER</div>
            <div class="header-title">Suraj Paul</div>
            <div class="header-subtitle">Live Posture Correction</div>
        </div>
        <div>
            <a class="insta-top-btn" href="https://www.instagram.com/suraj_fits_24?igsh=MzczMDFjdnk3bw==" target="_blank">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="white">
                    <path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/>
                </svg>
                @suraj_fits_24
            </a>
        </div>
    </div>
""", unsafe_allow_html=True)

if "run_camera" not in st.session_state:
    st.session_state.run_camera = False

# --- SIDEBAR CONTROLS ---
st.sidebar.markdown("## 🏋️‍♂️ Choose Your Body Part Which You Want To Train")

selected_split = st.sidebar.selectbox(
    "Select Workout:",
    options=list(EXERCISE_CONFIG.keys())
)

exercise_options = EXERCISE_CONFIG[selected_split]
selected_ex_key = st.sidebar.selectbox(
    "Select Exercise:",
    options=list(exercise_options.keys()),
    format_func=lambda x: exercise_options[x]["display_name"]
)

config = exercise_options[selected_ex_key]

def start_feed():
    st.session_state.run_camera = True

def stop_feed():
    st.session_state.run_camera = False

# Assign type="primary" to START (Green) and type="secondary" to STOP (Red)
col_btn1, col_btn2 = st.sidebar.columns(2)
col_btn1.button("▶️ START", type="primary", use_container_width=True, on_click=start_feed)
col_btn2.button("⏹️ STOP", type="secondary", use_container_width=True, on_click=stop_feed)

# --- MAIN WORKSPACE TABS ---
tab_analyzer, tab_tutorial, tab_diet = st.tabs([
    "🎥 LIVE FORM ANALYZER", 
    "📹 EXERCISE TUTORIALS", 
    "🥗 DIET & NUTRITION ASSISTANT"
])

# TAB 1: TUTORIALS
with tab_tutorial:
    st.markdown(f"### 📖 {selected_split} — {config['display_name']}")
    col_vid, col_rules = st.columns([1.8, 1])
    
    with col_vid:
        st.video(config["tutorial_url"])
    
    with col_rules:
        st.markdown("#### 🎯 Biomechanical Cue Checkpoints")
        for rule in config["posture_rules"]:
            st.markdown(f"<div class='rule-card'>✔️ {rule}</div>", unsafe_allow_html=True)

# TAB 2: LIVE ANALYZER
with tab_analyzer:
    col_feed, col_stats = st.columns([2.5, 1])
    
    with col_feed:
        frame_placeholder = st.empty()
    
    with col_stats:
        st.markdown("### 📊 POSTURE METRICS")
        angle_metric = st.metric(label="Joint Angle", value="0°")
        status_container = st.empty()
        status_container.markdown("<div class='status-good'>SYSTEM READY</div>", unsafe_allow_html=True)

# TAB 3: DIET ASSISTANT
with tab_diet:
    st.markdown("### 🥗 Smart Diet & Macro Planner Assistant")
    st.markdown("Calculate daily targets for calories, protein, carbs, and fats based on your physical metrics and goals.")

    col_in1, col_in2 = st.columns(2)
    
    with col_in1:
        weight_kg = st.number_input("Current Weight (kg):", min_value=30.0, max_value=200.0, value=70.0, step=0.5)
        height_cm = st.number_input("Height (cm):", min_value=120.0, max_value=230.0, value=175.0, step=1.0)
        age = st.number_input("Age (years):", min_value=12, max_value=90, value=20)
    
    with col_in2:
        gender = st.selectbox("Gender:", ["Male", "Female"])
        activity_level = st.selectbox(
            "Activity Level:",
            [
                "Sedentary (Office job / minimal exercise)",
                "Lightly Active (1-3 gym workouts/week)",
                "Moderately Active (3-5 gym workouts/week)",
                "Very Active (6-7 intense workouts/week)"
            ]
        )
        fitness_goal = st.selectbox(
            "Target Goal:",
            [
                "Cut / Fat Loss (-20% Deficit)",
                "Lean Bulk (+10% Surplus)",
                "Maintenance / Recomp"
            ]
        )

    if st.button("⚡ GENERATE NUTRITION PLAN", type="primary"):
        if gender == "Male":
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
        else:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161

        mult_map = {
            "Sedentary (Office job / minimal exercise)": 1.2,
            "Lightly Active (1-3 gym workouts/week)": 1.375,
            "Moderately Active (3-5 gym workouts/week)": 1.55,
            "Very Active (6-7 intense workouts/week)": 1.725
        }
        tdee = bmr * mult_map[activity_level]

        if "Cut" in fitness_goal:
            target_calories = tdee * 0.80
            protein_g = weight_kg * 2.2
        elif "Bulk" in fitness_goal:
            target_calories = tdee * 1.10
            protein_g = weight_kg * 2.0
        else:
            target_calories = tdee
            protein_g = weight_kg * 1.8

        fats_g = (target_calories * 0.25) / 9
        carbs_g = (target_calories - (protein_g * 4) - (fats_g * 9)) / 4

        st.markdown("---")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Target Calories", f"{int(target_calories)} kcal/day")
        m2.metric("Protein Target", f"{int(protein_g)} g/day")
        m3.metric("Carbohydrates", f"{int(carbs_g)} g/day")
        m4.metric("Fats", f"{int(fats_g)} g/day")

        st.markdown("#### 📝 Sample Daily Meal Structure")
        if "Cut" in fitness_goal:
            st.info("""
            * **Meal 1 (Breakfast):** 4 egg whites + 1 whole egg + 50g oats in water with berries.
            * **Meal 2 (Lunch):** 150g chicken breast / paneer + 100g cooked rice + green salad.
            * **Meal 3 (Pre-Workout):** 1 black coffee / green tea + 1 banana + scoop of whey.
            * **Meal 4 (Dinner):** 150g fish / tofu + steamed broccoli and spinach.
            """)
        else:
            st.success("""
            * **Meal 1 (Breakfast):** 3 whole eggs + 80g oats in milk + peanut butter + 1 banana.
            * **Meal 2 (Lunch):** 200g chicken breast / soya chunks + 150g cooked rice + dal + salad.
            * **Meal 3 (Pre-Workout):** Peanut butter toast + 1 scoop whey protein.
            * **Meal 4 (Dinner):** 200g paneer / fish + rice or roti + mixed veg curry.
            """)

# --- CAMERA & LIVE VOICE PROCESSING LOOP ---
if st.session_state.run_camera:
    model = YOLO("yolo11n-pose.pt")
    tts = TextToSpeechManager()
    
    tts.speak(f"Starting posture check for {config['display_name']}.")

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    form_status = "PERFECT FORM"
    is_warning = False

    while cap.isOpened() and st.session_state.run_camera:
        ret, frame = cap.read()
        if not ret:
            st.error("Error: Unable to open camera.")
            break

        results = model(frame, stream=True, device='cpu', verbose=False)

        for r in results:
            annotated_frame = r.plot()

            if r.keypoints is not None and len(r.keypoints.data) > 0:
                kpts = r.keypoints.data[0]

                pt_a = get_joint_coordinates(kpts, config["joints"]["a"])
                pt_b = get_joint_coordinates(kpts, config["joints"]["b"])
                pt_c = get_joint_coordinates(kpts, config["joints"]["c"])

                if pt_a and pt_b and pt_c:
                    angle = calculate_angle(pt_a, pt_b, pt_c)

                    if angle < config["min_safe_angle"]:
                        form_status = config["warning_msg"]
                        is_warning = True
                        tts.speak(config["warning_msg"])
                    else:
                        form_status = "PERFECT POSTURE"
                        is_warning = False

                    box_color = (0, 0, 255) if is_warning else (0, 255, 0)
                    cv2.putText(
                        annotated_frame, f"Angle: {int(angle)} deg",
                        (int(pt_b[0]) + 15, int(pt_b[1])),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, box_color, 2
                    )

                    angle_metric.metric("Joint Angle", f"{int(angle)}°")

            if is_warning:
                status_container.markdown(f"<div class='status-bad'>⚠️ {form_status}</div>", unsafe_allow_html=True)
            else:
                status_container.markdown(f"<div class='status-good'>✅ {form_status}</div>", unsafe_allow_html=True)

            frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
            frame_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)

    cap.release()
    frame_placeholder.empty()