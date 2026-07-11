# UML Diagrams 📊

This document contains the Unified Modeling Language (UML) diagrams for the **AI Smart Healthcare Assistant** project. These diagrams represent the functional requirements, static structure, process sequences, and behavioral flows of the application.

---

## 1. Use Case Diagram
Describes the system boundaries, actors, and use cases (functions) available to each user role.

```mermaid
rect id1["System Boundary: AI Smart Healthcare Assistant"]
    actor Patient
    actor Admin

    Patient --> (Sign Up / Register)
    Patient --> (Log In / Sign In)
    Patient --> (Input Symptoms / Upload Report)
    Patient --> (Get Disease Prediction)
    Patient --> (Download PDF Health Report)
    Patient --> (Chat with AI Medical Bot)
    Patient --> (Manage Appointment Reminders)
    Patient --> (View Analytics Dashboard & BMI)
    Patient --> (Submit Rating & Feedback)

    Admin --> (Log In / Sign In)
    Admin --> (Manage User Profiles)
    Admin --> (View System Security Logs)
    Admin --> (Monitor Feedback Log)
    
    (Input Symptoms / Upload Report) ..> (Get Disease Prediction) : <<include>>
    (Get Disease Prediction) ..> (Download PDF Health Report) : <<extend>>
end
```

---

## 2. Class Diagram
Represents the static structure of the codebase, detailing object classes, attributes, methods, and relationships.

```mermaid
classDiagram
    class DBManager {
        +init_db()
        +get_connection()
        +register_user(username, email, password)
        +login_user(username_or_email, password)
        +save_prediction(user_id, symptoms, predicted_disease, confidence_score, risk_level, recs)
        +get_prediction_history(user_id)
        +save_chat_message(user_id, role, message)
        +get_chat_history(user_id)
        +save_reminder(user_id, doctor_name, date, time, notes)
        +get_reminders(user_id)
        +delete_reminder(reminder_id, user_id)
        +save_feedback(user_id, rating, comments)
        +admin_get_all_users()
        +admin_get_all_feedback()
        +admin_get_system_logs()
    }

    class AuthHelper {
        +hash_password(password)
        +check_password(password, hashed)
    }

    class MedicalChatbot {
        +knowledge_base: dict
        +load_knowledge_base()
        +clean_text(text)
        +get_response(user_query)
    }

    class PDFGenerator {
        +generate_health_report(filepath, username, email, bmi_data, prediction_data)
    }

    class MLDiagnosticModel {
        +model: RandomForest
        +features: list
        +label_encoder: LabelEncoder
        +predict(symptoms_vector)
        +predict_proba(symptoms_vector)
    }

    class StreamlitApp {
        +session_state: dict
        +render_sidebar()
        +render_home()
        +render_diagnostics()
        +render_chat()
        +render_appointments()
        +render_dashboard()
        +render_admin()
    }

    StreamlitApp --> DBManager : Query/Save Data
    StreamlitApp --> AuthHelper : Hash / Verify Passwords
    StreamlitApp --> MedicalChatbot : Send Queries / Get RAG
    StreamlitApp --> PDFGenerator : Trigger PDF Compile
    StreamlitApp --> MLDiagnosticModel : Input Symptom Vector
    DBManager --> AuthHelper : Uses Hashing
```

---

## 3. Sequence Diagram (Symptom Checker & PDF Report Process)
Traces the sequential interactions between system components during a patient checkup and report generation.

```mermaid
sequenceDiagram
    autonumber
    actor Patient
    participant App as Streamlit UI
    participant Model as ML Diagnostic Engine
    participant DB as SQLite DB Manager
    participant PDF as PDF Report Generator

    Patient->>App: Selects symptoms & clicks 'Predict'
    activate App
    App->>Model: Sends binary symptoms array
    activate Model
    Model->>Model: Processes vector with RF Classifier
    Model-->>App: Returns predicted disease & confidence
    deactivate Model

    App->>DB: Saves assessment logs (save_prediction)
    activate DB
    DB-->>App: Confirm save success
    deactivate DB
    App-->>Patient: Displays condition, confidence, & diets

    Patient->>App: Inputs height/weight & clicks 'Download PDF'
    App->>PDF: Triggers compile (generate_health_report)
    activate PDF
    PDF-->>App: Writes PDF file to local server path
    deactivate PDF
    App-->>Patient: Delivers PDF download link
    deactivate App
```

---

## 4. Activity Diagram (User Sign-In and Role Routing Flow)
Represents the procedural flow of control for a user signing in and navigating.

```mermaid
stateDiagram-v2
    [*] --> Start
    Start --> LoginAttempt: Enter Credentials
    LoginAttempt --> ValidateCredentials: Check username/email & password
    ValidateCredentials --> Failed: Match Fail
    Failed --> LoginAttempt: Show Error
    
    ValidateCredentials --> Success: Match Success
    Success --> SetSessionState: Load user_id, username, email, is_admin
    SetSessionState --> CheckRole: Is user admin?
    
    CheckRole --> AdminView: Yes (is_admin = 1)
    CheckRole --> PatientView: No (is_admin = 0)
    
    AdminView --> LogOut: Select Logout
    PatientView --> LogOut: Select Logout
    
    LogOut --> [*]: Clear Session States
```
