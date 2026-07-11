# Project Viva Questions & Answers 🎓

This document contains 30+ critical questions and answers designed to prepare you for your final year project presentation and Viva examination. These cover the engineering choices, machine learning models, database architecture, chatbot systems, and advanced features of the **AI Smart Healthcare Assistant**.

---

## 🧠 Machine Learning (ML) & Data Science

### Q1. What is the core objective of the Machine Learning model in this project?
**Ans:** The core objective is to perform multi-class classification. The model takes a binary vector representing the presence (1) or absence (0) of 132 different symptoms and classifies the input into one of 41 potential medical diseases.

### Q2. Which machine learning algorithms did you evaluate, and which one performed best?
**Ans:** We trained and compared four algorithms:
1. **Random Forest Classifier** (Accuracy: **99.90%**)
2. **Naive Bayes (MultinomialNB)** (Accuracy: **99.80%**)
3. **XGBoost Classifier** (Accuracy: **99.59%**)
4. **Decision Tree Classifier** (Accuracy: **89.02%**)
The **Random Forest** model performed the best and was saved using `joblib` as our primary diagnostic engine.

### Q3. Why did Random Forest perform better than a single Decision Tree?
**Ans:** A single Decision Tree is prone to overfitting and is sensitive to small changes in training data. Random Forest is an ensemble learning method that builds multiple decision trees (in our case, 100 estimators) and merges their predictions (voting). This reduces variance, prevents overfitting, and yields a highly stable, accurate classifier.

### Q4. How is the symptom input structured for the model?
**Ans:** The features are structured as a 132-dimensional binary array (0 or 1). For example, if a patient selects "itching" and "skin rash", those indices in the array are set to `1` and the rest are set to `0`. This vector is then fed to `model.predict()` and `model.predict_proba()`.

### Q5. What is the difference between `predict` and `predict_proba` in your code?
**Ans:**
* `predict(X)` returns the class label (disease index) with the highest probability.
* `predict_proba(X)` returns an array of probabilities for all 41 diseases. We query this array to calculate the **confidence score** (the probability assigned to the predicted class).

### Q6. How did you split the dataset, and what is "stratify"?
**Ans:** We split the dataset into **80% training** and **20% testing**. We set `stratify=y_encoded` inside `train_test_split`. Stratification ensures that the train and test splits have the same proportion of each of the 41 disease classes as the original dataset, preventing bias.

### Q7. What are Accuracy, Precision, Recall, and F1-Score?
**Ans:**
* **Accuracy:** The ratio of correctly predicted instances to total instances.
* **Precision:** The ratio of true positives to total predicted positives. (Of all predicted cases of disease X, how many were correct?)
* **Recall (Sensitivity):** The ratio of true positives to actual positives. (Of all actual cases of disease X, how many did the model identify?)
* **F1-Score:** The harmonic mean of Precision and Recall. It is the best metric for balanced evaluation.

### Q8. Why is Naive Bayes highly accurate in this specific project?
**Ans:** Naive Bayes operates on the assumption of feature independence. In our synthetic dataset, symptoms are modeled as independent features indicating specific diseases. Because multinomial text-like models work extremely well with sparse binary keyword matrices, Naive Bayes achieved near-perfect accuracy.

---

## 🤖 Natural Language Processing (NLP) & RAG Chatbot

### Q9. What does RAG stand for, and how is it implemented here?
**Ans:** **RAG** stands for **Retrieval-Augmented Generation**. Instead of relying on a static generative model, we retrieve structured facts (descriptions, precautions, diet plans, risk levels) from our local knowledge base (`disease_info.json`) matching the keywords/symptoms detected in the user's query. This retrieved context is then formatted into a cohesive clinical report.

### Q10. How does the chatbot support Roman Urdu queries?
**Ans:** We implemented a mapping dictionary (`URDU_MAPPING`) containing common Roman Urdu symptoms (e.g. "bukhar" -> "high_fever", "khansi" -> "cough", "khujli" -> "itching"). When the query is scanned, these Roman Urdu words are translated into system symptoms, triggering RAG lookups.

### Q11. What is the advantage of using a local RAG chatbot over a public LLM API (like OpenAI)?
**Ans:**
1. **Privacy**: Medical query histories remain local and secure on our server.
2. **Cost**: Zero API token expenses.
3. **No Hallucinations**: Because information is strictly retrieved from a curated medical database, the chatbot will not invent fake precautions or incorrect diets.

---

## 🗄️ Database, Security & Architecture

### Q12. Why did you choose SQLite as the database engine?
**Ans:** SQLite is a self-contained, serverless, zero-configuration SQL database. It is stored as a single file (`database.db`), making it portable and easy to distribute for project demonstrations without requiring an external database server like MySQL or PostgreSQL.

### Q13. How do you handle password security in the application?
**Ans:** We use the `bcrypt` library. We never store plain passwords. When signing up, `bcrypt.hashpw` generates a secure one-way salted password hash. During login, the password entered by the user is verified against this stored hash.

### Q14. What is a "Salt" in cryptography?
**Ans:** A salt is a random string added to the password before hashing. It ensures that identical passwords result in different hashes, protecting the database against pre-computed table attacks (rainbow table attacks).

### Q15. How does the admin authorization system function?
**Ans:** The `users` table contains an `is_admin` integer column (0 for patients, 1 for admin). When logging in, this flag is loaded into `st.session_state.is_admin`. If True, Streamlit reveals the Admin Panel tab containing SQL grids for user details, feedbacks, and system logs.

---

## 💻 Web App & Interface (Streamlit)

### Q16. How does Streamlit manage state across user clicks?
**Ans:** Streamlit rerun the entire script from top to bottom on every user interaction (clicks, inputs). To preserve user state (such as login tokens, selected symptoms, or chat messages) across reruns, we utilize `st.session_state` variables.

### Q17. What is the purpose of `@st.cache_resource` in your app?
**Ans:** `@st.cache_resource` caches the loaded machine learning model and chatbot objects. Without caching, the app would re-load heavy `.joblib` files from the disk on every single click, degrading user experience.

### Q18. How is the downloadable PDF report created?
**Ans:** We use **ReportLab**. We build a Flowable document using tables, paragraph styles, and custom dividers, compiling calculated BMI data, predicted disease metrics, and customized diet precautions into a PDF file stream saved locally and served to the user.

### Q19. How did you implement browser-based Voice Symptom Input?
**Ans:** We embedded a custom HTML5 component containing JavaScript that calls the browser's native Web Speech API (`window.SpeechRecognition`). This records the user's voice, transcribes it to text on the client-side, and alerts the user to apply it to the symptom selector.

### Q20. How does the Medical Report PDF Parser extract symptoms?
**Ans:** It uses `pypdf.PdfReader` to extract raw text content from uploaded clinical reports. It converts the text to lowercase and scans it for matches against our list of 132 symptom keywords. Matching keywords are flagged and added to the checkup array.

---

## 🛠️ Software Engineering & Testing

### Q21. Explain the directory hierarchy and its modularity.
**Ans:** The project is divided logically:
* `data/` for clinical raw data and JSON knowledge bases.
* `database/` for SQLite operations (`db_manager.py`).
* `models/` for ML pipelines and serialized models.
* `utils/` for utility scripts (auth, RAG, PDFs, presentations).
* Root containing entry point `app.py`.
This isolates layers to facilitate parallel edits.

### Q22. How did you perform functional testing on the ML model?
**Ans:** We evaluated the models on unseen test data (20% of the dataset) using a confusion matrix, classification report, and out-of-bag accuracy assessments to ensure zero overfitting and verified high F1-Scores.

### Q23. How do you handle database connections safely to prevent locking?
**Ans:** SQLite can lock when multiple write connections occur. In `db_manager.py`, each CRUD function opens a local connection `sqlite3.connect()`, executes the queries inside a try-except-finally block, commits, and calls `conn.close()` to release the lock immediately.

### Q24. What future enhancements can be added to make this a commercial healthcare platform?
**Ans:**
1. **Nearby Hospital Integration**: Google Maps API to locate clinics.
2. **SMS/Email alerts**: Twilio notifications for appointment reminders.
3. **IoT Smartwatch Syncing**: Active tracking of vitals.
4. **Urdu Text-To-Speech**: For visually impaired users.

---

## 💡 PowerPoint Presentation & Deliverables

### Q25. How did you generate the project PowerPoint presentation slides?
**Ans:** We utilized the `python-pptx` package. We wrote a python script `utils/ppt_generator.py` that builds an eight-slide presentation containing project visions, architecture layers, DB fields, ML comparison grids, and roadmap items, saving it as `AI_Smart_Healthcare_Assistant_Presentation.pptx`.

### Q26. Can your application handle multiple users logging in at the same time?
**Ans:** Yes. Streamlit spawns a separate session connection for each connected browser tab. The global SQLite database manager handles concurrent read requests, and session states are isolated per client.

### Q27. What is the role of `requirements.txt`?
**Ans:** It lists all Python packages and their specific versions required to run the project. Running `pip install -r requirements.txt` allows any developer to replicate the exact development environment.

### Q28. What is the purpose of `.gitignore`?
**Ans:** It prevents tracking of unnecessary files (like virtual env folders, runtime binary database caches, and patient PDF reports) in our Git repository, keeping the codebase clean.

### Q29. How is the "Health Risk Score" calculated in the dashboard?
**Ans:** It uses a heuristic formula:
* Base score is 10.
* Adds 15 points if the BMI category is Underweight/Overweight, or 30 points if Obese.
* Adds up to 45 points based on the ratio of High Risk predictions in the user's history, and 20 points for Moderate Risk predictions.
This outputs a total score out of 100 representing their health risk level.

### Q30. Why is a disclaimer included in the PDF and UI?
**Ans:** AI clinical predictions are statistical classifications. In healthcare, incorrect predictions (false positives/negatives) can lead to self-medication or neglected illnesses. The disclaimer protects developers legally and reminds patients to seek professional validation.
