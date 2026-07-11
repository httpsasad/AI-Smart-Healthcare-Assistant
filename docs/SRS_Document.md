# Software Requirements Specification (SRS) 📑

**Project Title:** AI Smart Healthcare Assistant with Intelligent Medical Chatbot  
**Document Version:** 1.0.0  
**Date:** July 2026  

---

## 1. Introduction

### 1.1 Purpose
This document specifies the software requirements for the **AI Smart Healthcare Assistant**. It provides details on functional requirements, system behavior, data structures, and security specifications for the clinical diagnostic classifier, RAG chatbot, and patient dashboards.

### 1.2 Intended Audience
This document is intended for project advisors, developers, QA testers, system administrators, and viva examiners reviewing this final year project.

### 1.3 Project Scope
The AI Smart Healthcare Assistant is an intelligent web application designed to assist patients in pre-clinical screening. It predicts potential medical diseases based on symptoms using Machine Learning, resolves patient queries via a bilingual AI RAG Chatbot, manages doctor appointments, tracks body mass index (BMI) indicators, and exports printable health reports.

---

## 2. Overall Description

### 2.1 Product Perspective
The system is a standalone web application built with Streamlit (frontend/backend server) and SQLite (relational storage). It operates on a local client-server architecture, enabling high-performance processing without requiring heavy backend servers.

```
+-------------------------------------------------------------------+
|                           Streamlit UI                            |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|               Auth / Logic / Prediction / Chat / PDF              |
+-------------------------------------------------------------------+
                                  |
            +---------------------+---------------------+
            |                                           |
            v                                           v
+-----------------------+                   +-----------------------+
|  SQLite (database.db) |                   |  Random Forest Model  |
+-----------------------+                   +-----------------------+
```

### 2.2 Product Functions
* User registration, secure login, and password encryption.
* Multi-select symptom matching diagnosing 41 clinical conditions.
* PDF Medical Report symptom parsing (Parser).
* Voice recognition symptom transcribing.
* Bilingual (English / Roman Urdu) Retrieval-Augmented Chatbot.
* Personal appointment calendar logger.
* BMI metric analyzer and health risk evaluator.
* Styled PDF health report generator.
* System activity logs and feedback logs tracking for administrators.

### 2.3 User Classes and Characteristics
1. **Patient (End User)**: Can register, log in, predict diseases, chat, check BMI, schedule appointments, review their analytics, and export reports.
2. **Administrator**: Can perform all patient functions, plus inspect user accounts, view ratings/feedback, and review security logs.

### 2.4 Operating Environment
* **Operating System**: Platform independent (Windows, macOS, Linux).
* **Language Runtime**: Python 3.10 or higher.
* **Database Engine**: SQLite3.
* **Web Browser**: Modern browsers (Google Chrome, Microsoft Edge, Mozilla Firefox, Safari) with JavaScript enabled.

---

## 3. System Features

### 3.1 Secure User Authentication
* **Input**: Username, Email, Password, Confirm Password.
* **Process**: Checks for username/email uniqueness. Hashes the password using `bcrypt` and writes to the `users` table.
* **Output**: Success message and session redirection to login page.

### 3.2 Machine Learning Symptom Checker
* **Input**: Selection of symptoms from a checklist of 132 fields.
* **Process**: Feeds a binary symptom vector to a trained Random Forest model. Calculates prediction probability confidence.
* **Output**: Predicted disease, confidence percentage, risk classification, precautions list, and diet suggestions.

### 3.3 Digital PDF Report Parser
* **Input**: Digital PDF clinical report upload.
* **Process**: Extracts text using `pypdf` and matches keywords against the 132 symptom parameters.
* **Output**: Identified symptoms checklist for patient verification.

### 3.4 Browser Voice Symptom Input
* **Input**: Browser microphone recording.
* **Process**: Utilizes the client-side browser Web Speech API for voice transcribing.
* **Output**: Text transcripts displayed to prefill symptom boxes.

### 3.5 AI Medical Chatbot
* **Input**: Symptoms queries in English or Roman Urdu.
* **Process**: Translates Roman Urdu terms, performs cosine/overlap matching on the clinical JSON database, and formats context facts.
* **Output**: Structured chatbot replies including precautions, diets, and disclaimers.

---

## 4. External Interface Requirements

### 4.1 User Interfaces
The user interface is built with Streamlit, styled with custom CSS matching a premium dark/light themed HSL layout, utilizing the *Outfit* Google Font and glassmorphism container panels for responsiveness.

### 4.2 Software Interfaces
* **OS**: SQLite library interface, file stream compilers.
* **Libraries**: Scikit-Learn, Pandas, NumPy, Plotly, ReportLab, python-pptx, pypdf.

---

## 5. Non-Functional Requirements

### 5.1 Safety and Legal Requirements
The system must include clear disclaimers stating that clinical predictions are educational prototypes and do not constitute professional medical diagnostics.

### 5.2 Security Specifications
* Plaintext passwords must never be stored.
* Database operations must use parameterized queries to prevent SQL Injection.
* Admin Panel access must require a verified `is_admin = 1` session state.

### 5.3 Reliability
The database must close connection queries immediately to prevent table locks. In the event of a model loader failure, the application must fall back gracefully to rule-based diagnostics.
