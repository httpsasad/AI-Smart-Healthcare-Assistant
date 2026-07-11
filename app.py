import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import os
import json
from datetime import datetime
from pypdf import PdfReader

# Database Manager Import
import database.db_manager as db
# PDF Report Generator Import
import utils.pdf_generator as pdf
# Chatbot Import
import utils.chatbot as cb

# Initialize database
db.init_db()

# --- Page Configurations & Premium Design System ---
st.set_page_config(
    page_title="AI Smart Healthcare Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject custom Google Fonts and premium CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Main App Background Styling */
    .stApp {
        background: linear-gradient(135deg, #F8FAFC 0%, #EFF6FF 100%);
    }
    
    /* Custom Styling for Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    [data-testid="stSidebar"] * {
        color: #F1F5F9 !important;
    }

    [data-testid="stSidebar"] select {
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }

    [data-testid="stSidebar"] div[role="radiogroup"] label {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        padding: 8px 12px;
        margin-bottom: 8px;
        transition: background 0.2s ease;
    }

    [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background: rgba(255, 255, 255, 0.1);
    }
    
    /* Premium Gradient Header */
    .premium-header {
        background: linear-gradient(135deg, #1E3A8A 0%, #10B981 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.4);
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px 0 rgba(31, 38, 135, 0.05);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 35px 0 rgba(31, 38, 135, 0.08);
    }
    
    /* Standard Forms Container Styling */
    div.stForm {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.4);
        padding: 30px !important;
        box-shadow: 0 10px 30px 0 rgba(31, 38, 135, 0.05);
    }
    
    /* Custom Button Styling */
    div.stButton > button {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%) !important;
        color: white !important;
        border: none !important;
        padding: 10px 24px !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 14px 0 rgba(30, 58, 138, 0.3) !important;
        transition: all 0.2s ease !important;
        width: 100%;
    }
    
    div.stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px 0 rgba(30, 58, 138, 0.4) !important;
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
    }

    div.stButton > button:active {
        transform: translateY(0px) !important;
    }

    /* Primary Forms Submit Button Styling */
    button[data-testid="stFormSubmitButton"] {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%) !important;
        color: white !important;
        border: none !important;
        padding: 10px 24px !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 14px 0 rgba(16, 185, 129, 0.3) !important;
        transition: all 0.2s ease !important;
        width: 100%;
    }

    button[data-testid="stFormSubmitButton"]:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px 0 rgba(16, 185, 129, 0.4) !important;
        background: linear-gradient(135deg, #059669 0%, #047857 100%) !important;
    }
    
    /* Quick Metric Tags */
    .metric-val {
        font-size: 2rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-top: 5px;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
    }
    
    /* Badges */
    .badge {
        padding: 6px 16px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    
    .badge-low { background-color: #D1FAE5; color: #065F46; border: 1px solid #A7F3D0; }
    .badge-mod { background-color: #FEF3C7; color: #92400E; border: 1px solid #FDE68A; }
    .badge-high { background-color: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }
    
    /* Customizing Streamlit Tabs */
    button[data-baseweb="tab"] {
        font-weight: 600 !important;
        color: #64748B !important;
        font-size: 1rem !important;
    }
    button[aria-selected="true"] {
        color: #1E3A8A !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session States
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "username" not in st.session_state:
    st.session_state.username = ""
if "email" not in st.session_state:
    st.session_state.email = ""
if "is_admin" not in st.session_state:
    st.session_state.is_admin = False
if "chatbot_messages" not in st.session_state:
    st.session_state.chatbot_messages = []
if "language" not in st.session_state:
    st.session_state.language = "English"

# Language Dictionary
LANG = {
    "English": {
        "title": "AI Smart Healthcare Assistant",
        "home": "Home",
        "diagnostic": "Diagnostics",
        "chat": "AI Chatbot",
        "reminders": "Appointments",
        "dashboard": "Dashboard",
        "feedback": "Feedback",
        "admin": "Admin Panel",
        "symptoms": "Symptoms",
        "predict": "Predict",
        "login": "Login",
        "signup": "Sign Up",
        "logout": "Logout",
        "admin_lbl": "Admin Mode Active",
        "disclaimer": "Disclaimer: This application is for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment."
    },
    "Urdu": {
        "title": "مصنوعی ذہانت طبی معاون",
        "home": "ہوم پیج",
        "diagnostic": "مرض کی تشخیص",
        "chat": "طبی چیٹ بوٹ",
        "reminders": "طبی ملاقاتیں (رمنڈرز)",
        "dashboard": "تجزیاتی ڈیش بورڈ",
        "feedback": "رائے (فیڈ بیک)",
        "admin": "ایڈمن پینل",
        "symptoms": "علامات",
        "predict": "تشخیص کریں",
        "login": "لاگ ان کریں",
        "signup": "سائن اپ کریں",
        "logout": "لاگ آؤٹ",
        "admin_lbl": "ایڈمن موڈ فعال ہے",
        "disclaimer": "تنبہیہ: یہ ایپلیکیشن صرف تعلیمی اور معلوماتی مقاصد کے لیے ہے۔ یہ کسی بھی طرح پیشہ ورانہ طبی مشورے، تشخیص، یا علاج کا متبادل نہیں ہے۔"
    }
}

# Select Active Translation Dict
L = LANG[st.session_state.language]

# Load ML Model and metadata safely
@st.cache_resource
def load_ml_model():
    model_path = os.path.join("models", "best_model.joblib")
    meta_path = os.path.join("models", "model_metadata.joblib")
    
    if os.path.exists(model_path) and os.path.exists(meta_path):
        try:
            model = joblib.load(model_path)
            meta = joblib.load(meta_path)
            return model, meta
        except Exception as e:
            st.error(f"Error loading models: {e}")
            return None, None
    else:
        return None, None

model, model_meta = load_ml_model()

# Load Chatbot Knowledge Base
@st.cache_resource
def load_chatbot():
    return cb.MedicalChatbot()

chatbot = load_chatbot()


# --- SIDEBAR: Navigation, Language, and Authentication ---
with st.sidebar:
    st.markdown('<div class="premium-header" style="font-size:1.8rem;">🩺 Smart Health</div>', unsafe_allow_html=True)
    st.write("---")
    
    # Language Toggle
    lang_opt = st.selectbox("🌐 Choose Language / زبان منتخب کریں", ["English", "Urdu"], index=0)
    if lang_opt != st.session_state.language:
        st.session_state.language = lang_opt
        st.rerun()
        
    st.write("---")
    
    # Navigation Options based on Auth
    nav_options = [L["home"]]
    
    if st.session_state.logged_in:
        nav_options.extend([
            L["diagnostic"],
            L["chat"],
            L["reminders"],
            L["dashboard"],
            L["feedback"]
        ])
        if st.session_state.is_admin:
            nav_options.append(L["admin"])
    else:
        nav_options.append(L["login"])
        nav_options.append(L["signup"])
        
    choice = st.radio("🧭 Navigate / نیویگیشن", nav_options)
    
    st.write("---")
    if st.session_state.logged_in:
        st.markdown(f"👤 **Logged in as:** `{st.session_state.username}`")
        if st.session_state.is_admin:
            st.markdown(f"⚡ `<font color='#10B981'><b>{L['admin_lbl']}</b></font>`", unsafe_allow_html=True)
        if st.button(L["logout"], use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = ""
            st.session_state.email = ""
            st.session_state.is_admin = False
            st.session_state.chatbot_messages = []
            db.log_event("INFO", "User logged out")
            st.rerun()


# --- PAGE 1: HOME ---
if choice == L["home"]:
    st.markdown(f'<div class="premium-header">{L["title"]}</div>', unsafe_allow_html=True)
    st.markdown("#### Clinical diagnostics and personal health intelligence at your fingertips.")
    
    st.write("---")
    
    # Feature Banner
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="glass-card">
            <h3 style="color:#1E3A8A;">🩺 Clinical Predictor</h3>
            <p>Our Random Forest classifier analyzes 132 different symptoms to diagnose 41 clinical conditions with confidence scoring.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="glass-card">
            <h3 style="color:#10B981;">💬 AI RAG Chatbot</h3>
            <p>Engage with our medical chatbot in English or Roman Urdu, backed by a medical knowledge base for diet and precautions.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="glass-card">
            <h3 style="color:#6366F1;">📊 Health Analytics</h3>
            <p>Track your calculated BMI, history metrics, and generate professional PDF health reports in seconds.</p>
        </div>
        """, unsafe_allow_html=True)
        
    # Extra Details / Quick Start
    st.markdown("### Advanced Features Included:")
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        st.markdown("🗣️ **Voice Input**: Speak your symptoms directly to the chatbot or diagnostic search.")
    with col_f2:
        st.markdown("📷 **Report Parser**: Upload a digital medical PDF report to automatically extract symptom parameters.")
    with col_f3:
        st.markdown("📅 **Appointment Reminders**: Schedule your doctor checkups with date/time logs.")
        
    st.write("---")
    st.info(L["disclaimer"])


# --- PAGE: SIGN UP ---
elif choice == L["signup"]:
    st.markdown(f'<div class="premium-header">{L["signup"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    with st.form("signup_form"):
        username = st.text_input("Username").strip()
        email = st.text_input("Email Address").strip()
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        
        submitted = st.form_submit_button(L["signup"], use_container_width=True)
        
        if submitted:
            if not username or not email or not password:
                st.error("Please fill in all fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            else:
                success, msg = db.register_user(username, email, password)
                if success:
                    st.success("Account created successfully! Please log in from the sidebar.")
                else:
                    st.error(msg)


# --- PAGE: LOGIN ---
elif choice == L["login"]:
    st.markdown(f'<div class="premium-header">{L["login"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    with st.form("login_form"):
        username_or_email = st.text_input("Username or Email").strip()
        password = st.text_input("Password", type="password")
        
        submitted = st.form_submit_button(L["login"], use_container_width=True)
        
        if submitted:
            if not username_or_email or not password:
                st.error("Please fill in all fields.")
            else:
                success, user = db.login_user(username_or_email, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user['id']
                    st.session_state.username = user['username']
                    st.session_state.email = user['email']
                    st.session_state.is_admin = bool(user['is_admin'])
                    st.success(f"Welcome back, {user['username']}!")
                    st.rerun()
                else:
                    st.error(user)


# --- PAGE: DISEASE DIAGNOSTICS ---
elif choice == L["diagnostic"]:
    st.markdown(f'<div class="premium-header">{L["diagnostic"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    if model_meta is None or model is None:
        st.error("Model artifacts not found. Please train models first.")
    else:
        features_list = model_meta["features"]
        label_encoder = model_meta["label_encoder"]
        
        col_checker, col_upload = st.columns([2, 1])
        
        # We will maintain the parsed/selected symptoms in session state
        if "selected_symptoms" not in st.session_state:
            st.session_state.selected_symptoms = []
            
        with col_upload:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("### 📷 Digital Report Parser")
            st.write("Upload your digital lab report in PDF format. We will scan the text to identify potential symptoms.")
            
            uploaded_file = st.file_uploader("Upload PDF Report", type=["pdf"])
            if uploaded_file is not None:
                try:
                    pdf_reader = PdfReader(uploaded_file)
                    report_text = ""
                    for page in pdf_reader.pages:
                        report_text += page.extract_text()
                        
                    # Extract symptoms matching
                    found_symptoms = []
                    report_text_lower = report_text.lower()
                    for sym in features_list:
                        sym_clean = sym.replace("_", " ")
                        # Check for matching keyword
                        if sym_clean in report_text_lower or sym in report_text_lower:
                            found_symptoms.append(sym)
                            
                    if found_symptoms:
                        st.success(f"Scan complete. Found {len(found_symptoms)} symptoms.")
                        for fs in found_symptoms:
                            st.write(f"- {fs.replace('_', ' ').title()}")
                        if st.button("Apply Symptoms to Checker"):
                            st.session_state.selected_symptoms = list(set(st.session_state.selected_symptoms + found_symptoms))
                            st.toast("Symptoms applied successfully!", icon="✅")
                    else:
                        st.warning("No clinical symptoms matched from the report.")
                except Exception as e:
                    st.error(f"Error parsing PDF: {e}")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Voice input helper in client browser using Web Speech API
            st.markdown('<div class="glass-card" style="margin-top:20px;">', unsafe_allow_html=True)
            st.markdown("### 🗣️ Voice Symptom Input")
            st.write("Click 'Record' and name your symptoms. They will be transcribed.")
            
            voice_html = """
            <div style="text-align: center;">
                <button id="rec_btn" style="background-color: #1E3A8A; color: white; border: none; padding: 10px 20px; border-radius: 20px; cursor: pointer; font-weight: bold;">🎙️ Record Voice</button>
                <div id="transcript" style="margin-top: 10px; font-style: italic; color: #4B5563;">Click button to start speaking...</div>
            </div>
            <script>
                const btn = document.getElementById('rec_btn');
                const text = document.getElementById('transcript');
                
                btn.addEventListener('click', () => {
                    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                    if (!SpeechRecognition) {
                        text.innerHTML = "Browser Speech recognition not supported.";
                        return;
                    }
                    const recognition = new SpeechRecognition();
                    recognition.lang = 'en-US';
                    recognition.interimResults = false;
                    recognition.maxAlternatives = 1;
                    
                    recognition.onstart = () => {
                        btn.style.backgroundColor = '#EF4444';
                        btn.innerHTML = '🔴 Listening...';
                        text.innerHTML = "Listening for symptoms...";
                    };
                    
                    recognition.onresult = (event) => {
                        const transcript = event.results[0][0].transcript;
                        text.innerHTML = "<b>Transcribed:</b> " + transcript;
                        btn.style.backgroundColor = '#1E3A8A';
                        btn.innerHTML = '🎙️ Record Voice';
                        
                        // We can alert the user to search or copy this
                        alert("Transcribed Symptoms: " + transcript + "\\n\\nPlease copy and paste this into the Search / Multi-select symptom box.");
                    };
                    
                    recognition.onerror = (e) => {
                        text.innerHTML = "Error occurred in recognition: " + e.error;
                        btn.style.backgroundColor = '#1E3A8A';
                        btn.innerHTML = '🎙️ Record Voice';
                    };
                    
                    recognition.onend = () => {
                        btn.style.backgroundColor = '#1E3A8A';
                        btn.innerHTML = '🎙️ Record Voice';
                    };
                    
                    recognition.start();
                });
            </script>
            """
            st.components.v1.html(voice_html, height=120)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col_checker:
            st.markdown("### Select Symptoms")
            # Present multi-select
            # Clean symptom names for UI dropdown
            clean_symptoms_list = {s.replace("_", " ").title(): s for s in features_list}
            
            # Map selected keys back to list values
            default_selections = [s.replace("_", " ").title() for s in st.session_state.selected_symptoms]
            
            selected_clean = st.multiselect(
                "Search and select symptoms from lists:",
                options=list(clean_symptoms_list.keys()),
                default=default_selections
            )
            
            # Save selections back to session state
            st.session_state.selected_symptoms = [clean_symptoms_list[s] for s in selected_clean]
            
            if st.button(L["predict"], use_container_width=True, type="primary"):
                if not st.session_state.selected_symptoms:
                    st.warning("Please select at least one symptom.")
                else:
                    # Prepare vector for prediction
                    vector = np.zeros(len(features_list))
                    for sym in st.session_state.selected_symptoms:
                        idx = features_list.index(sym)
                        vector[idx] = 1
                        
                    # Model Prediction
                    pred_idx = model.predict([vector])[0]
                    pred_disease = label_encoder.inverse_transform([pred_idx])[0]
                    
                    # Probabilities
                    probs = model.predict_proba([vector])[0]
                    confidence = probs[pred_idx]
                    
                    # Retrieve disease info from knowledge base
                    disease_info = chatbot.knowledge_base.get(pred_disease, {})
                    risk_level = disease_info.get("risk_level", "Moderate")
                    precautions = disease_info.get("precautions", [])
                    diet_rec = disease_info.get("diet", {}).get("recommend", "N/A")
                    diet_avoid = disease_info.get("diet", {}).get("avoid", "N/A")
                    
                    # Display Results
                    st.success("Diagnostic Assessment Completed!")
                    
                    col_res1, col_res2, col_res3 = st.columns(3)
                    with col_res1:
                        st.markdown(f"""
                        <div class="glass-card">
                            <div class="metric-label">Predicted Condition</div>
                            <div class="metric-val" style="font-size:1.6rem;">{pred_disease}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    with col_res2:
                        st.markdown(f"""
                        <div class="glass-card">
                            <div class="metric-label">Diagnostic Confidence</div>
                            <div class="metric-val">{confidence*100:.1f}%</div>
                        </div>
                        """, unsafe_allow_html=True)
                    with col_res3:
                        badge_class = "badge-low" if risk_level == "Low" else "badge-mod" if risk_level == "Moderate" else "badge-high"
                        st.markdown(f"""
                        <div class="glass-card">
                            <div class="metric-label">Assessment Risk Level</div>
                            <div style="margin-top:10px;"><span class="badge {badge_class}">{risk_level}</span></div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                    st.markdown("### Detailed Clinical Information")
                    st.write(f"**Description:** {disease_info.get('description', 'No description available.')}")
                    
                    col_details1, col_details2 = st.columns(2)
                    with col_details1:
                        st.markdown("#### 📋 Recommended Precautions")
                        for p in precautions:
                            st.write(f"- {p}")
                    with col_details2:
                        st.markdown("#### 🍎 Dietary Guidelines")
                        st.write(f"**Recommended Foods:** {diet_rec}")
                        st.write(f"**Foods to Avoid:** {diet_avoid}")
                        
                    # Save to Prediction History
                    symptoms_str = ", ".join(st.session_state.selected_symptoms)
                    precautions_str = ", ".join(precautions)
                    recommendations_str = f"Precautions: {precautions_str} | Recommend Diet: {diet_rec} | Avoid Diet: {diet_avoid}"
                    
                    db.save_prediction(
                        st.session_state.user_id,
                        symptoms_str,
                        pred_disease,
                        float(confidence),
                        risk_level,
                        recommendations_str
                    )
                    
                    # Generate PDF Report option
                    st.write("---")
                    st.write("### PDF Report Generation")
                    
                    # Calculate BMI for report (if history contains weights, otherwise ask)
                    height_m = st.number_input("Height (meters) for PDF Report", min_value=0.5, max_value=2.5, value=1.75)
                    weight_kg = st.number_input("Weight (kg) for PDF Report", min_value=10.0, max_value=200.0, value=70.0)
                    
                    bmi_val = weight_kg / (height_m ** 2)
                    bmi_cat = "Normal" if bmi_val < 25 else "Overweight" if bmi_val < 30 else "Obese" if bmi_val >= 30 else "Underweight"
                    
                    bmi_data = {
                        "height": height_m,
                        "weight": weight_kg,
                        "bmi": bmi_val,
                        "category": bmi_cat
                    }
                    
                    pred_data = {
                        "symptoms": st.session_state.selected_symptoms,
                        "predicted_disease": pred_disease,
                        "confidence_score": confidence,
                        "risk_level": risk_level,
                        "precautions": precautions,
                        "diet_recommend": diet_rec,
                        "diet_avoid": diet_avoid
                    }
                    
                    report_filename = f"reports/Health_Report_{st.session_state.username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
                    
                    if st.button("Generate & Download PDF Health Report", use_container_width=True):
                        pdf.generate_health_report(
                            report_filename,
                            st.session_state.username,
                            st.session_state.email,
                            bmi_data,
                            pred_data
                        )
                        # Read PDF to download
                        with open(report_filename, "rb") as f:
                            pdf_bytes = f.read()
                        st.download_button(
                            label="📥 Download Generated PDF Report",
                            data=pdf_bytes,
                            file_name=os.path.basename(report_filename),
                            mime="application/pdf",
                            use_container_width=True
                        )


# --- PAGE: AI CHATBOT ---
elif choice == L["chat"]:
    st.markdown(f'<div class="premium-header">{L["chat"]}</div>', unsafe_allow_html=True)
    st.markdown("##### Retrieval-Augmented Generation (RAG) assistant for English and Roman Urdu symptoms query.")
    st.write("---")
    
    # Load chat history from DB
    if not st.session_state.chatbot_messages:
        db_history = db.get_chat_history(st.session_state.user_id)
        if db_history:
            st.session_state.chatbot_messages = db_history
        else:
            st.session_state.chatbot_messages = [
                {"role": "assistant", "message": "Hello! I am your AI Medical Assistant. Tell me how you are feeling today."}
            ]
            
    # Display message history
    for msg in st.session_state.chatbot_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["message"])
            
    # Text input
    user_input = st.chat_input("Write symptoms here (e.g. 'I have joint pain and chills' / 'Mujhe bukhar hai')")
    
    if user_input:
        # Save user message in list and DB
        st.session_state.chatbot_messages.append({"role": "user", "message": user_input})
        db.save_chat_message(st.session_state.user_id, "user", user_input)
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)
            
        # Get AI response
        bot_response = chatbot.get_response(user_input)
        
        # Save bot response in list and DB
        st.session_state.chatbot_messages.append({"role": "assistant", "message": bot_response})
        db.save_chat_message(st.session_state.user_id, "assistant", bot_response)
        
        # Display bot response
        with st.chat_message("assistant"):
            st.markdown(bot_response)
            
    # Clear Chat option
    if st.button("🧹 Clear Chat History", type="secondary"):
        db.clear_chat_history(st.session_state.user_id)
        st.session_state.chatbot_messages = [
            {"role": "assistant", "message": "Chat history cleared. Tell me how you are feeling today."}
        ]
        st.rerun()


# --- PAGE: APPOINTMENT REMINDERS ---
elif choice == L["reminders"]:
    st.markdown(f'<div class="premium-header">{L["reminders"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    col_add, col_list = st.columns([1, 2])
    
    with col_add:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 📅 Add Appointment")
        with st.form("reminder_form"):
            doc_name = st.text_input("Doctor's Name").strip()
            app_date = st.date_input("Appointment Date", min_value=datetime.today())
            app_time = st.time_input("Appointment Time")
            notes = st.text_area("Notes / Reasons").strip()
            
            submitted = st.form_submit_button("Save Reminder", use_container_width=True)
            
            if submitted:
                if not doc_name:
                    st.error("Please specify Doctor's Name.")
                else:
                    date_str = app_date.strftime("%Y-%m-%d")
                    time_str = app_time.strftime("%H:%M")
                    db.save_reminder(st.session_state.user_id, doc_name, date_str, time_str, notes)
                    st.success(f"Reminder saved for Dr. {doc_name}!")
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_list:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 📋 Active Reminders")
        
        reminders = db.get_reminders(st.session_state.user_id)
        if not reminders:
            st.info("No upcoming appointments scheduled.")
        else:
            for rem in reminders:
                col_rem_details, col_rem_del = st.columns([4, 1])
                with col_rem_details:
                    st.markdown(f"👨‍⚕️ **Dr. {rem['doctor_name']}**")
                    st.write(f"📆 Date: `{rem['appointment_date']}` | 🕒 Time: `{rem['appointment_time']}`")
                    if rem['notes']:
                        st.write(f"📝 Notes: *{rem['notes']}*")
                with col_rem_del:
                    if st.button("🗑️ Delete", key=f"del_{rem['id']}"):
                        db.delete_reminder(rem['id'], st.session_state.user_id)
                        st.success("Deleted!")
                        st.rerun()
                st.write("---")
        st.markdown('</div>', unsafe_allow_html=True)


# --- PAGE: ANALYTICS & DASHBOARD ---
elif choice == L["dashboard"]:
    st.markdown(f'<div class="premium-header">{L["dashboard"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    # 1. BMI Section
    st.markdown("### 📊 Personal BMI Analyzer")
    col_input, col_chart = st.columns([1, 2])
    
    with col_input:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        h_m = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.75, step=0.01)
        w_kg = st.number_input("Weight (kg)", min_value=10.0, max_value=200.0, value=70.0, step=0.5)
        
        bmi = w_kg / (h_m ** 2)
        category = "Normal" if bmi < 25 else "Overweight" if bmi < 30 else "Obese" if bmi >= 30 else "Underweight"
        
        st.markdown(f"**BMI Value:** `{bmi:.2f}`")
        st.markdown(f"**Category:** `{category}`")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_chart:
        # Custom BMI gauge chart
        fig_bmi = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = bmi,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Body Mass Index", 'font': {'size': 20}},
            gauge = {
                'axis': {'range': [10, 40], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "#1E3A8A"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [10, 18.5], 'color': '#93C5FD'},  # Underweight Blue
                    {'range': [18.5, 25], 'color': '#A7F3D0'},  # Normal Green
                    {'range': [25, 30], 'color': '#FDE68A'},    # Overweight Yellow
                    {'range': [30, 40], 'color': '#FCA5A5'}     # Obese Red
                ],
            }
        ))
        fig_bmi.update_layout(height=250, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_bmi, use_container_width=True)
        
    st.write("---")
    
    # 2. Prediction history and risk stats
    st.markdown("### 🕒 Clinical History & Analytics")
    history = db.get_prediction_history(st.session_state.user_id)
    
    if not history:
        st.info("No diagnosis history recorded yet. Use the symptom checker to populate.")
    else:
        df_hist = pd.DataFrame(history)
        
        # Display Table
        st.markdown("#### Diagnostic logs")
        st.dataframe(df_hist[['date_time', 'predicted_disease', 'confidence_score', 'risk_level']], use_container_width=True)
        
        st.write("---")
        
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            st.markdown("#### Predicted Conditions Frequency")
            fig_freq = px.bar(
                df_hist, 
                x='predicted_disease', 
                color='predicted_disease', 
                title="Diseases Distribution",
                labels={'predicted_disease': 'Condition'}
            )
            st.plotly_chart(fig_freq, use_container_width=True)
            
        with col_c2:
            st.markdown("#### Risk Distribution Breakdown")
            fig_pie = px.pie(
                df_hist, 
                names='risk_level', 
                title="Risk Assessment Shares",
                color='risk_level',
                color_discrete_map={'Low': '#10B981', 'Moderate': '#F59E0B', 'High': '#EF4444'}
            )
            st.plotly_chart(fig_pie, use_container_width=True)
            
        # Overall health risk score logic
        st.write("---")
        st.markdown("### ❤️ Overall Health Risk Analysis")
        # Calculate score out of 100 based on predictions risk level and BMI category
        high_count = len(df_hist[df_hist['risk_level'] == 'High'])
        mod_count = len(df_hist[df_hist['risk_level'] == 'Moderate'])
        total_count = len(df_hist)
        
        risk_score = 10.0 # Base
        if category == "Underweight" or category == "Overweight":
            risk_score += 15
        elif category == "Obese":
            risk_score += 30
            
        if total_count > 0:
            risk_score += (high_count / total_count) * 45
            risk_score += (mod_count / total_count) * 20
            
        risk_score = min(100.0, risk_score)
        
        # Show health score indicator
        st.markdown(f"#### Calculated Health Risk Score: `{risk_score:.1f}%`")
        if risk_score < 35:
            st.success("✅ Your overall clinical risk profile is low. Keep up a active and healthy lifestyle!")
        elif risk_score < 65:
            st.warning("⚠️ Your risk profile is moderate. Maintain dietary limits, check appointments, and monitor symptoms.")
        else:
            st.error("🚨 Your risk profile is high. Please consult a doctor immediately to review clinical predictions.")


# --- PAGE: FEEDBACK ---
elif choice == L["feedback"]:
    st.markdown(f'<div class="premium-header">{L["feedback"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    with st.form("feedback_form"):
        rating = st.slider("Rating (Stars)", min_value=1, max_value=5, value=5)
        comments = st.text_area("Your Feedback / Suggestions").strip()
        
        submitted = st.form_submit_button("Submit Feedback", use_container_width=True)
        
        if submitted:
            db.save_feedback(st.session_state.user_id, rating, comments)
            st.success("Thank you for your valuable feedback!")


# --- PAGE: ADMIN PANEL (ADMIN ONLY) ---
elif choice == L["admin"] and st.session_state.is_admin:
    st.markdown(f'<div class="premium-header">{L["admin"]}</div>', unsafe_allow_html=True)
    st.write("---")
    
    tab_users, tab_feedback, tab_logs = st.tabs(["👥 Accounts", "💬 Feedback Logs", "📝 System Events"])
    
    with tab_users:
        st.markdown("### User accounts list")
        users = db.admin_get_all_users()
        st.dataframe(pd.DataFrame(users), use_container_width=True)
        
    with tab_feedback:
        st.markdown("### Feedback submissions logs")
        feedback = db.admin_get_all_feedback()
        st.dataframe(pd.DataFrame(feedback), use_container_width=True)
        
    with tab_logs:
        st.markdown("### System Security & Event Logs")
        logs = db.admin_get_system_logs(150)
        st.dataframe(pd.DataFrame(logs), use_container_width=True)
