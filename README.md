# AI Smart Healthcare Assistant with Intelligent Medical Chatbot 🩺

A professional, end-to-end AI-powered healthcare platform designed for patient symptom checking, disease prediction, interactive clinical RAG chatting, and health report compilation. Developed as a final year project utilizing a modern Streamlit interface, SQLite backend database, Scikit-learn ML model, and ReportLab PDF compiler.

---

## 🚀 Key Features
1. **Secure Authentication System**: Secure sign-up, sign-in, and role-based permissions (Patients and Administrators) utilizing BCrypt password hashing.
2. **Symptom Checker & ML Diagnostics**: Multi-select interface analyzing 132 different symptoms to predict 41 clinical conditions with a confidence score and risk level assessment.
3. **📷 Digital Lab Report Parser**: Extract text from digital PDF medical reports using `pypdf` to identify matching symptoms and pre-fill selections.
4. **🗣️ Browser Voice Recording Input**: Speech recognition interface using the browser's Web Speech API to input symptoms.
5. **🤖 Local RAG Medical Chatbot**: Context-aware clinical chat assistant supporting English and Roman Urdu inputs, backed by a medical knowledge base mapping.
6. **📅 Appointment Scheduler**: Personal organizer to save, view, and clear future consults.
7. **📊 Health Analytics & BMI Calculator**: Visual dash containing dynamic Plotly charts (bar, pie, indicator gauges), past history logs, and clinical health risk scores.
8. **📄 Downloadable PDF Report**: Compiles results, BMI category, precautions, and dietary recommendations into a formatted PDF file.
9. **🛠️ Admin Panel Dashboard**: Allows designated admins to inspect user logs, security events, and user feedback ratings.

---

## Screenshots

> Captured locally with a demo account and demo symptom input. Model output is educational only and not medical advice.

![Home](screenshots/home.png)
*Home / feature overview.*

![Symptom checker](screenshots/symptom-checker.png)
*Symptom checker / diagnostics entry.*

![Example diagnosis result](screenshots/diagnosis-result.png)
*Example result from demo symptoms using the bundled model (educational demo only).*

![AI chatbot](screenshots/chatbot.png)
*AI chatbot example response, with disclaimer.*

![Dashboard](screenshots/dashboard.png)
*Dashboard with BMI analyzer and diagnostic history for the local demo account.*

## 🛠️ Technology Stack
* **Frontend UI**: Streamlit, Custom HTML5 components, CSS3 (Outfit Google Fonts, Glassmorphism, tailored gradients)
* **Database**: SQLite3 (relational tables for logs, feedback, history, appointments, users)
* **Machine Learning**: Scikit-Learn (Random Forest Classifier, Decision Tree, Naive Bayes), XGBoost, Joblib (model serialization)
* **Data Processing**: Pandas, NumPy
* **Visuals & Utilities**: Plotly (gauges/charts), ReportLab (PDF generator), PyPDF (text extractor), BCrypt (hashing), python-pptx (presentation generator)

---

## 📂 Project Directory Structure
```
d:\ai health\
│
├── app.py                      # Main Streamlit web application
├── requirements.txt            # Python environment dependencies
├── .gitignore                  # Git tracking ignore rules
├── AI_Smart_Healthcare_Presentation.pptx # Generated PPT presentation slides
│
├── data/
│   ├── generate_dataset.py     # Script to generate raw clinical data & JSON mapping
│   ├── disease_dataset.csv     # Synthetic clinical dataset of symptoms
│   └── disease_info.json       # Disease descriptions, precautions, and diet advice
│
├── database/
│   ├── db_manager.py           # SQLite connection setup, schemas, and CRUD functions
│   └── database.db             # SQLite binary database file (generated at runtime)
│
├── models/
│   ├── train.py                # ML pipeline training and comparison script
│   ├── best_model.joblib       # Serialized Random Forest Classifier
│   ├── model_metadata.joblib   # Serialized features, label encoders, and stats
│   └── model_comparison.json   # JSON file containing model accuracy metrics
│
├── utils/
│   ├── auth.py                 # Hashing wrappers using BCrypt
│   ├── chatbot.py              # Local RAG-based chatbot logic
│   ├── pdf_generator.py        # PDF compiler using ReportLab flowables
│   └── ppt_generator.py        # Presentation slide generator using python-pptx
│
└── reports/                    # Local folder storing generated PDF reports (runtime)
```

---

## 📊 Machine Learning Model Comparison
Our training pipeline evaluates multiple supervised classification models on a dataset of 4,920 samples mapping 132 binary symptoms to 41 target diseases:

| Classification Model | Testing Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | **99.90%** | **99.90%** | **99.90%** | **99.90%** |
| **Naive Bayes** | 99.80% | 99.81% | 99.80% | 99.80% |
| **XGBoost Classifier** | 99.59% | 99.61% | 99.59% | 99.59% |
| **Decision Tree** | 89.02% | 89.50% | 89.02% | 89.03% |

*Note: The **Random Forest Classifier** was selected and exported as the primary diagnostic engine due to superior generalization and accuracy.*

---

## ⚙️ Installation & Running Guide

### Prerequisites
Make sure you have **Python 3.10+** and **Git** installed on your system.

### 1. Clone or Setup the Workspace
Ensure all project files are located in your working directory.

### 2. Set Up a Virtual Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1

# Activate on Linux/macOS
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Populate Database & Train Models
```bash
# Generate the dataset and disease info
python data/generate_dataset.py

# Train classification models and save the best one
python models/train.py

# Generate presentation slides
python utils/ppt_generator.py
```

### 5. Launch the Streamlit Web Application
```bash
streamlit run app.py
```
*The app will automatically open in your default browser at `http://localhost:8501/`.*

---

## 👤 Administrator Access
Set the administrator credentials via environment variables before first run (for example `ADMIN_EMAIL` and `ADMIN_PASSWORD` in a local `.env` file that is not committed to Git). Do not commit real credentials to this repository.

---

## ⚠️ Disclaimer
This system is an AI-driven educational prototype and does not provide certified medical diagnoses. Always consult a qualified general practitioner or healthcare provider for any real-world health conditions or emergency concerns.
