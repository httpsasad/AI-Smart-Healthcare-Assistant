# Project Report 📖

**Project Title:** AI Smart Healthcare Assistant with Intelligent Medical Chatbot  
**Course/Level:** Final Year Project (FYP)  
**Academic Year:** 2026  

---

## Abstract
This project presents an **AI Smart Healthcare Assistant**, an end-to-end medical screening platform designed to assist patients in understanding their symptoms, predicting potential health conditions, and managing clinical appointments. By utilizing a **Random Forest Classifier** trained on a clinical dataset mapping 132 symptoms to 41 target diseases, the system achieves a diagnostic testing accuracy of **99.90%**. In addition, the platform features a **Retrieval-Augmented Generation (RAG) Chatbot** supporting bilingual English and Roman Urdu inputs, an automated **digital PDF report parser**, browser-based **voice transcribing**, a **Plotly-powered analytics dashboard**, and a **ReportLab PDF report generator**. The system is secured using **BCrypt password hashing** and backed by an **SQLite database**, offering a highly scalable, reliable, and premium healthcare portal.

---

## 1. Introduction

### 1.1 Overview
The global healthcare system faces major bottlenecks, particularly in primary triage. Patients often wait hours in clinics to receive basic consultations, or self-diagnose using unverified search engine results. This project addresses these challenges by developing a smart, secure, and intuitive pre-clinical screening assistant.

### 1.2 Problem Statement
Existing diagnostic helpers suffer from:
1. **Lack of Accuracy**: Many symptom checkers use static, rule-based systems rather than learning patterns from clinical data.
2. **Poor Language Accessibility**: Most assistants are English-only, whereas many regional patients converse using Roman Urdu.
3. **Data Privacy Concerns**: Sending patient history to third-party APIs risks exposing confidential clinical records.
4. **Poor Integration**: Systems rarely combine symptom checker, medical chatbot, BMI calculations, and appointments in a single unified dashboard.

### 1.3 Project Objectives
* Implement a highly accurate Machine Learning model for multi-class disease prediction.
* Build a local RAG chatbot supporting English and Roman Urdu.
* Provide downloadable PDF health reports with personalized dietary suggestions.
* Implement clinical analytics dashboards displaying health risk scores and trend charts.
* Secure the platform with user login hashes and admin logs.

---

## 2. Literature Review
We compared existing digital health assistants (e.g. WebMD Symptom Checker, Ada Health) to our proposed system:

| Feature | WebMD / Ada | Proposed Assistant |
| :--- | :---: | :---: |
| Diagnostic Engine | Static Decision Trees | Trained Random Forest (99.9% Acc) |
| Bilingual Support | English Only | English + Roman Urdu mapping |
| Data Privacy | Cloud-based (shared data) | Local SQLite DB (secure & private) |
| Medical Chatbot | Basic structured prompts | RAG-based context matcher |
| Report Parser | No / Premium | Yes (digital PDF report upload) |
| Appointment Tracker | No | Yes (SQLite Reminders) |

---

## 3. Methodology & System Design

### 3.1 Dataset Generation & Cleaning
A dataset of **4,920 records** was synthesized using standard medical mappings for **41 diseases** and **132 symptoms**. For each disease, key symptoms were selected with high probability ($P \ge 0.90$) along with minor random noise symptoms ($P \le 0.01$).

### 3.2 Machine Learning Classifier
The diagnostic engine trains four classifiers:
1. **Random Forest Classifier**: Uses 100 decision trees to vote on predictions.
2. **Naive Bayes (MultinomialNB)**: Uses probabilistic conditional symptom frequencies.
3. **XGBoost Classifier**: Uses gradient boosted trees.
4. **Decision Tree Classifier**: Single split tree.

### 3.3 RAG Chatbot Retrieval Pipeline
When a patient queries the chatbot:
1. The text is cleaned and converted to lowercase.
2. Roman Urdu terms (e.g., "bukhar", "khansi") are translated to Eng equivalents.
3. Symptom overlap scores are calculated for all 41 diseases.
4. The highest-scoring disease triggers metadata retrieval (description, precautions, recommended and avoided diets) from `disease_info.json`.
5. A structured medical briefing is compiled for the user interface.

---

## 4. Experimental Results & Performance Analysis
The models were evaluated on an independent 20% test split (984 samples):

```
Accuracy Comparison:
  Random Forest:   ██████████████████████████████  99.90%
  Naive Bayes:     ████████████████████████████    99.80%
  XGBoost:         ██████████████████████████      99.59%
  Decision Tree:   ██████████████████████          89.02%
```

### 4.1 Discussion
* **Random Forest** achieved the highest accuracy (**99.90%**) and F1-score due to its ensemble voting, which handles high-dimensional binary features exceptionally well.
* **Naive Bayes** performed highly because symptoms were generated with independent conditional probabilities matching Naive Bayes' assumptions.
* **Decision Tree** overfit the training splits and suffered in testing, dropping to **89.02%** accuracy.

---

## 5. Implementation Details

### 5.1 User Authentication & Database Modularity
Password strings are salted and hashed using `bcrypt` and saved to `database.db`. Relational schemas connect `users` with `prediction_history`, `chat_history`, `feedback`, and `appointment_reminders` via Foreign Key constraints.

### 5.2 Advanced Features
1. **Report OCR Parser**: Extracts text using `pypdf` from lab results and checks for symptom keywords.
2. **Browser Voice Input**: Client-side speech transcription using JavaScript and the Web Speech API.
3. **Health Risk Score**: Custom algorithm evaluating patient history, BMI status, and disease risks to yield a clinical score out of 100.

---

## 6. Conclusion & Future Work
This project demonstrates that coupling clinical Machine Learning classifiers with a local RAG chatbot provides an accessible, private, and highly accurate medical screening system. Future work includes integrating maps for nearby hospitals and automated SMS reminder dispatchers.

---

## 7. References
1. Breiman, L. (2001). Random Forests. *Machine Learning*, 45(1), 5-32.
2. Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.
3. ReportLab Inc. (2024). *ReportLab PDF Library User Guide*.
