import os
import json
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INFO_PATH = os.path.join(BASE_DIR, 'data', 'disease_info.json')

# Simple mapping of Roman Urdu and Urdu terms to symptoms or general questions
URDU_MAPPING = {
    "khujli": "itching",
    "rash": "skin_rash",
    "danay": "skin_rash",
    "zukam": "continuous_sneezing",
    "cheenk": "continuous_sneezing",
    "sardi": "chills",
    "kanpani": "shivering",
    "bukhar": "high_fever",
    "thakawat": "fatigue",
    "sardard": "headache",
    "sar dard": "headache",
    "ulti": "vomiting",
    "matli": "nausea",
    "khansi": "cough",
    "saans": "breathlessness",
    "pet dard": "stomach_pain",
    "sine me dard": "chest_pain",
    "chati me dard": "chest_pain",
    "kamzori": "weakness_in_limbs",
    "chakkar": "dizziness",
    "kabz": "constipation",
    "pechish": "diarrhoea",
    "dast": "diarrhoea",
    "pyaas": "dehydration"
}

class MedicalChatbot:
    def __init__(self):
        self.knowledge_base = {}
        self.load_knowledge_base()

    def load_knowledge_base(self):
        """
        Load the disease metadata to act as the medical knowledge base.
        """
        try:
            if os.path.exists(INFO_PATH):
                with open(INFO_PATH, 'r') as f:
                    self.knowledge_base = json.load(f)
            else:
                self.knowledge_base = {}
        except Exception as e:
            print(f"Error loading knowledge base: {e}")
            self.knowledge_base = {}

    def clean_text(self, text):
        """
        Clean input text by converting to lowercase and removing special characters.
        """
        return re.sub(r'[^\w\s]', '', text.lower())

    def get_response(self, user_query):
        """
        Processes query, performs keyword-based RAG from the knowledge base, and returns a structured response.
        Supports both English and Roman Urdu inputs.
        """
        cleaned_query = self.clean_text(user_query)
        
        # Check if the query is a general greeting
        greetings = ["hi", "hello", "hey", "assalam", "salam", "aoa", "greetings", "help"]
        if any(word in cleaned_query.split() for word in greetings):
            return (
                "👋 **Hello! I am your AI Medical Assistant.**\n\n"
                "I can help you understand symptoms, predict potential health issues, suggest dietary plans, and generate health reports. "
                "You can tell me how you are feeling (e.g., *'I have a headache and high fever'*, or in Urdu: *'Mujhe bukhar aur khansi hai'*).\n\n"
                "⚠️ *Disclaimer: I am an AI, not a doctor. In case of emergency, please consult a healthcare professional.*"
            )
            
        # Detect symptoms in user query (English + Urdu translation)
        matched_symptoms = set()
        
        # Check for English symptom keywords
        # We will loop through the symptoms list and see if they appear in the query
        from data.generate_dataset import SYMPTOMS
        for sym in SYMPTOMS:
            sym_clean = sym.replace("_", " ")
            if sym_clean in cleaned_query or sym in cleaned_query:
                matched_symptoms.add(sym)
                
        # Check for Urdu mapping
        for urdu_word, eng_sym in URDU_MAPPING.items():
            if urdu_word in cleaned_query:
                matched_symptoms.add(eng_sym)

        # If we matched symptoms, retrieve matching diseases
        if matched_symptoms:
            # Score diseases by how many of their key symptoms are matched
            disease_scores = {}
            from data.generate_dataset import DISEASE_SYMPTOMS_MAP
            
            for disease, syms in DISEASE_SYMPTOMS_MAP.items():
                overlap = len(matched_symptoms.intersection(syms))
                if overlap > 0:
                    disease_scores[disease] = overlap / len(syms) # Normalized score
                    
            if disease_scores:
                # Get top matching disease
                top_disease = max(disease_scores, key=disease_scores.get)
                info = self.knowledge_base.get(top_disease, {})
                
                # Format RAG response
                matched_symptom_names = ", ".join([s.replace("_", " ") for s in matched_symptoms])
                
                response = f"🩺 **Symptom Analysis & Information Retrieval (RAG)**\n\n"
                response += f"Based on your symptoms (*{matched_symptom_names}*), they align closely with: **{top_disease}**.\n\n"
                
                if info:
                    response += f"**Description:**\n{info.get('description', 'No description available.')}\n\n"
                    response += f"**⚠️ Risk Level:** `{info.get('risk_level', 'Moderate')}`\n\n"
                    
                    response += "**📋 Recommended Precautions:**\n"
                    for i, prec in enumerate(info.get('precautions', []), 1):
                        response += f"{i}. {prec}\n"
                    response += "\n"
                    
                    diet = info.get('diet', {})
                    response += "**🍎 Dietary Recommendations:**\n"
                    response += f"- **Recommended Foods:** {diet.get('recommend', 'N/A')}\n"
                    response += f"- **Foods to Avoid:** {diet.get('avoid', 'N/A')}\n\n"
                
                response += "⚠️ **Important Medical Disclaimer:** This advice is generated by an AI assistant using standard medical guidelines. It is for informational purposes only. If symptoms persist or worsen, please consult a qualified doctor immediately."
                return response
            
        # Check for disease names directly
        for disease, info in self.knowledge_base.items():
            if disease.lower() in cleaned_query:
                response = f"🔍 **Information on {disease}:**\n\n"
                response += f"**Description:** {info.get('description', 'No description available.')}\n\n"
                response += f"**⚠️ Risk Level:** `{info.get('risk_level', 'Moderate')}`\n\n"
                
                response += "**📋 Recommended Precautions:**\n"
                for i, prec in enumerate(info.get('precautions', []), 1):
                    response += f"{i}. {prec}\n"
                response += "\n"
                
                diet = info.get('diet', {})
                response += "**🍎 Dietary Recommendations:**\n"
                response += f"- **Recommended Foods:** {diet.get('recommend', 'N/A')}\n"
                response += f"- **Foods to Avoid:** {diet.get('avoid', 'N/A')}\n\n"
                
                response += "⚠️ **Important Medical Disclaimer:** This advice is for informational purposes only. Please consult a doctor."
                return response

        # Fallback if no matching symptom or disease found
        return (
            "🤖 **AI Medical Chatbot:**\n\n"
            "I couldn't identify specific symptoms or diseases in your query. "
            "Could you please specify your symptoms more clearly? (e.g. 'I have a high fever, chills, and vomiting').\n\n"
            "If you want to know about a specific disease like *Diabetes* or *Malaria*, just ask me: *'What is Diabetes?'* or *'Mujhe malaria ke bare me batao'*.\n\n"
            "⚠️ *Disclaimer: I am an AI, not a doctor. Please consult a physician in case of severe health issues.*"
        )
