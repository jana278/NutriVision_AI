# app.py
# NutriVision AI — Interactive Multimedia Meal Scanner & Nutritional Analytics Web App
# Built with Streamlit, OpenCV, Pre-trained Deep Neural Network (nateraw/food), Plotly & gTTS

import io
import cv2
import numpy as np
import pandas as pd
from PIL import Image
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification
import plotly.graph_objects as go
from gtts import gTTS
import streamlit as st

from nutrition_data import get_food_info, calculate_daily_targets

# ==============================================================================
# 1. PAGE CONFIGURATION & CUSTOM UI STYLING
# ==============================================================================
st.set_page_config(
    page_title="NutriVision AI | Smart Meal & Calorie Analyzer",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* Main background and typography */
    .main {
        background-color: #F8FAFC;
    }
    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, #0F4C5C 0%, #2A9D8F 100%);
        padding: 1.8rem 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 24px rgba(15, 76, 92, 0.15);
    }
    .hero-title {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .hero-sub {
        font-size: 1.05rem;
        opacity: 0.92;
        margin-top: 0.4rem;
    }
    /* Metric Cards */
    .metric-card {
        background: white;
        padding: 1.2rem;
        border-radius: 14px;
        border-left: 5px solid #2A9D8F;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.05);
        text-align: center;
    }
    .metric-val {
        font-size: 1.75rem;
        font-weight: 800;
        color: #0F4C5C;
        margin: 0.2rem 0;
    }
    .metric-lbl {
        font-size: 0.85rem;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    /* Health Tip Box */
    .tip-box {
        background-color: #ECFDF5;
        border: 1px solid #A7F3D0;
        border-left: 5px solid #10B981;
        padding: 1rem 1.2rem;
        border-radius: 10px;
        color: #065F46;
        font-size: 0.98rem;
        margin-top: 0.8rem;
    }
</style>
""", unsafe_allow_html=True)


# ==============================================================================
# 2. CACHED NEURAL NETWORK LOADER (Runs once per server session)
# ==============================================================================
@st.cache_resource(show_spinner="Loading Deep Neural Network (Food-101 Classifier)...")
def load_food_model():
    model_name = "nateraw/food"
    processor = AutoImageProcessor.from_pretrained(model_name)
    model = AutoModelForImageClassification.from_pretrained(model_name)
    model.eval()
    return processor, model


# ==============================================================================
# 3. OPENCV MULTIMEDIA IMAGE PROCESSING PIPELINE
# ==============================================================================
def process_image_opencv(pil_img: Image.Image):
    """
    Processes any user-uploaded PIL image using OpenCV:
    - Standardizes to 224x224 RGB
    - Applies Gaussian Blur & Canny Edge Detection
    - Extracts contours (ROI) to estimate plate coverage / portion multiplier
    - Computes RGB color histograms
    """
    img_rgb = np.array(pil_img.convert("RGB"))
    img_resized = cv2.resize(img_rgb, (224, 224))

    # Grayscale + Gaussian Blur for noise reduction
    gray = cv2.cvtColor(img_resized, cv2.COLOR_RGB2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Canny Edge Detection
    edges = cv2.Canny(blurred, threshold1=60, threshold2=150)

    # Contour Extraction & Overlay
    contours, _ = cv2.findContours(edges.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contour_overlay = img_resized.copy()
    cv2.drawContours(contour_overlay, contours, -1, (42, 157, 143), 2)

    # Estimate portion scale from visual edge/food density
    edge_density = np.count_nonzero(edges) / (224 * 224)
    portion_multiplier = round(min(1.25, max(0.85, 0.85 + edge_density * 2.0)), 2)

    # RGB Color Histograms
    hist_fig = go.Figure()
    for idx, (col_name, hex_col) in enumerate([("Red", "#EF4444"), ("Green", "#10B981"), ("Blue", "#3B82F6")]):
        hist = cv2.calcHist([img_resized], [idx], None, [256], [0, 256]).flatten()
        hist_fig.add_trace(go.Scatter(y=hist, mode="lines", name=col_name, line=dict(color=hex_col, width=2)))
    hist_fig.update_layout(
        title="RGB Color Distribution Histogram",
        xaxis_title="Pixel Intensity (0–255)",
        yaxis_title="Frequency",
        height=270,
        margin=dict(l=20, r=20, t=40, b=20),
        template="plotly_white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )

    return {
        "resized_rgb": img_resized,
        "edges": edges,
        "contour_overlay": contour_overlay,
        "portion_multiplier": portion_multiplier,
        "hist_fig": hist_fig
    }


# ==============================================================================
# 4. NEURAL NETWORK INFERENCE & NUTRITION ANALYTICS
# ==============================================================================
def predict_and_analyze(pil_img: Image.Image, processor, model, portion_choice: str, cv_multiplier: float):
    inputs = processor(images=pil_img.convert("RGB"), return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)[0]

    top3_probs, top3_indices = torch.topk(probs, 3)
    predictions = []
    for prob, idx in zip(top3_probs, top3_indices):
        raw_label = model.config.id2label[idx.item()]
        predictions.append({
            "raw_label": raw_label,
            "name": raw_label.replace("_", " ").title(),
            "confidence": round(prob.item() * 100, 2)
        })

    portion_map = {
        "Auto (OpenCV ROI Estimated)": cv_multiplier,
        "Small Portion (0.75x)": 0.75,
        "Standard / Medium (1.0x)": 1.0,
        "Large Portion (1.35x)": 1.35
    }
    multiplier = portion_map.get(portion_choice, 1.0)

    best_pred = predictions[0]
    base_info = get_food_info(best_pred["raw_label"])

    nutrition = {
        "meal_name": base_info["display_name"],
        "category": base_info["category"],
        "confidence": best_pred["confidence"],
        "multiplier": multiplier,
        "calories": round(base_info["calories"] * multiplier),
        "protein": round(base_info["protein"] * multiplier, 1),
        "carbs": round(base_info["carbs"] * multiplier, 1),
        "fats": round(base_info["fats"] * multiplier, 1),
        "tip": base_info["tip"]
    }
    return predictions, nutrition


# ==============================================================================
# 5. SIDEBAR: USER PROFILE & DAILY CALORIE TARGETS
# ==============================================================================
with st.sidebar:
    st.markdown("## 👤 Personal Wellness Profile")
    st.caption("Customize your body metrics to calculate daily calorie & macro goals.")

    gender = st.selectbox("Gender", ["Female", "Male"])
    col_a, col_b = st.columns(2)
    with col_a:
        weight_kg = st.number_input("Weight (kg)", min_value=35.0, max_value=200.0, value=70.0, step=0.5)
    with col_b:
        height_cm = st.number_input("Height (cm)", min_value=130.0, max_value=220.0, value=165.0, step=1.0)

    age = st.slider("Age", min_value=15, max_value=80, value=21)
    activity_level = st.selectbox(
        "Activity Level",
        [
            "Sedentary (Little/No Exercise)",
            "Lightly Active (1–3 days/week)",
            "Moderately Active (3–5 days/week)",
            "Very Active (6–7 days/week)"
        ],
        index=2
    )
    goal = st.selectbox(
        "Fitness Goal",
        ["Maintain Weight", "Weight Loss (-400 kcal)", "Muscle Gain (+300 kcal)"]
    )

    daily_targets = calculate_daily_targets(weight_kg, height_cm, age, gender, activity_level, goal)

    st.divider()
    st.markdown("### 🎯 Daily Targets")
    st.metric("Daily Calorie Goal", f"{daily_targets['calories']} kcal", f"BMR: {daily_targets['bmr']} kcal")
    st.write(f"**Protein:** {daily_targets['protein']}g  |  **Carbs:** {daily_targets['carbs']}g  |  **Fats:** {daily_targets['fats']}g")


# ==============================================================================
# 6. MAIN INTERFACE: HERO HEADER & DYNAMIC IMAGE UPLOADER
# ==============================================================================
st.markdown("""
<div class="hero-box">
    <div class="hero-title">🥗 NutriVision AI</div>
    <div class="hero-sub">Upload any meal photo for instant OpenCV Computer Vision analysis, Deep Neural Network food recognition, and personalized macro tracking.</div>
</div>
""", unsafe_allow_html=True)

# Load model
processor, model = load_food_model()

# Upload & Portion Controls
ctrl_col1, ctrl_col2 = st.columns([2, 1])
with ctrl_col1:
    uploaded_file = st.file_uploader(
        "📸 Upload a Meal Image (Any format: JPG, JPEG, PNG, WEBP)",
        type=["jpg", "jpeg", "png", "webp"]
    )
with ctrl_col2:
    portion_choice = st.selectbox(
        "🍽️ Portion Size Calibration",
        [
            "Auto (OpenCV ROI Estimated)",
            "Small Portion (0.75x)",
            "Standard / Medium (1.0x)",
            "Large Portion (1.35x)"
        ]
    )

if uploaded_file is not None:
    user_image = Image.open(uploaded_file)

    with st.spinner("Running OpenCV Computer Vision & Deep Neural Network inference..."):
        cv_out = process_image_opencv(user_image)
        top3_preds, nutri = predict_and_analyze(
            user_image, processor, model, portion_choice, cv_out["portion_multiplier"]
        )

    # --------------------------------------------------------------------------
    # SECTION A: DETECTION RESULT & KEY METRIC CARDS
    # --------------------------------------------------------------------------
    st.markdown(f"### 🔍 Detected Meal: **{nutri['meal_name']}** `{nutri['category']}` — Confidence: **{nutri['confidence']}%**")

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"<div class='metric-card'><div class='metric-lbl'>Calories ({nutri['multiplier']}x)</div><div class='metric-val'>{nutri['calories']} kcal</div></div>", unsafe_allow_html=True)
    with m2:
        st.markdown(f"<div class='metric-card'><div class='metric-lbl'>Protein</div><div class='metric-val'>{nutri['protein']} g</div></div>", unsafe_allow_html=True)
    with m3:
        st.markdown(f"<div class='metric-card'><div class='metric-lbl'>Carbohydrates</div><div class='metric-val'>{nutri['carbs']} g</div></div>", unsafe_allow_html=True)
    with m4:
        st.markdown(f"<div class='metric-card'><div class='metric-lbl'>Fats</div><div class='metric-val'>{nutri['fats']} g</div></div>", unsafe_allow_html=True)

    st.markdown(f"<div class='tip-box'>💡 <strong>Smart Nutritionist Tip:</strong> {nutri['tip']}</div>", unsafe_allow_html=True)

    st.divider()

    # --------------------------------------------------------------------------
    # SECTION B: OPENCV MULTIMEDIA PROCESSING PIPELINE
    # --------------------------------------------------------------------------
    st.subheader("🖥️ Stage 1: OpenCV Multimedia Image Processing")
    v1, v2, v3, v4 = st.columns([1, 1, 1, 1.4])
    with v1:
        st.image(cv_out["resized_rgb"], caption="1. Standardized RGB (224×224)", use_container_width=True)
    with v2:
        st.image(cv_out["edges"], caption="2. Canny Edge Detection", use_container_width=True)
    with v3:
        st.image(cv_out["contour_overlay"], caption=f"3. Food Contour ROI ({cv_out['portion_multiplier']}x)", use_container_width=True)
    with v4:
        st.plotly_chart(cv_out["hist_fig"], use_container_width=True)

    st.divider()

    # --------------------------------------------------------------------------
    # SECTION C: DATA VISUALIZATION & TOP-3 PREDICTIONS
    # --------------------------------------------------------------------------
    st.subheader("📊 Stage 2: Nutritional Analytics & Neural Network Confidence")
    c1, c2, c3 = st.columns([1.1, 1.1, 0.9])

    with c1:
        donut_fig = go.Figure(
            data=[
                go.Pie(
                    labels=["Protein (g)", "Carbs (g)", "Fats (g)"],
                    values=[nutri["protein"], nutri["carbs"], nutri["fats"]],
                    hole=0.48,
                    marker_colors=["#2A9D8F", "#E9C46A", "#E76F51"],
                    textinfo="label+percent"
                )
            ]
        )
        donut_fig.update_layout(
            title="Macronutrient Ratio",
            height=340,
            margin=dict(l=10, r=10, t=45, b=10),
            showlegend=False
        )
        st.plotly_chart(donut_fig, use_container_width=True)

    with c2:
        remaining = max(0, daily_targets["calories"] - nutri["calories"])
        bar_fig = go.Figure(
            data=[
                go.Bar(
                    x=["This Meal", "Remaining Budget", "Daily Target"],
                    y=[nutri["calories"], remaining, daily_targets["calories"]],
                    marker_color=["#0F4C5C", "#2A9D8F", "#94A3B8"],
                    text=[f"{nutri['calories']} kcal", f"{remaining} kcal", f"{daily_targets['calories']} kcal"],
                    textposition="auto"
                )
            ]
        )
        bar_fig.update_layout(
            title="Meal vs. Daily Calorie Allowance",
            height=340,
            margin=dict(l=10, r=10, t=45, b=10),
            template="plotly_white"
        )
        st.plotly_chart(bar_fig, use_container_width=True)

    with c3:
        st.markdown("#### 🧠 Top-3 NN Predictions")
        for rank, item in enumerate(top3_preds, start=1):
            st.write(f"**{rank}. {item['name']}**")
            st.progress(min(100, int(item["confidence"])) / 100.0, text=f"{item['confidence']}% confidence")

        st.markdown("#### 🔊 Voice Summary (Multimedia)")
        voice_msg = (
            f"Detected {nutri['meal_name']} with {nutri['confidence']} percent confidence. "
            f"Estimated calories: {nutri['calories']} kilocalories. {nutri['tip']}"
        )
        tts = gTTS(text=voice_msg, lang="en")
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        st.audio(audio_bytes, format="audio/mp3")

else:
    st.info("👆 Upload any meal photo above (e.g., pizza, salad, burger, sushi, steak, pasta) to launch the live OpenCV & Neural Network pipeline!")
