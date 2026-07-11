import pandas as pd
import numpy as np
import json
import os

# Create the data directory if it doesn't exist
os.makedirs(os.path.dirname(__file__), exist_ok=True)

# List of all 132 symptoms
SYMPTOMS = [
    "itching", "skin_rash", "nodal_skin_eruptions", "continuous_sneezing", "shivering", "chills", "joint_pain", 
    "stomach_pain", "acidity", "ulcers_on_tongue", "muscle_wasting", "vomiting", "burning_micturition", 
    "spotting_urination", "fatigue", "weight_gain", "anxiety", "cold_hands_and_feets", "mood_swings", 
    "weight_loss", "restlessness", "lethargy", "patches_in_throat", "irregular_sugar_level", "cough", 
    "high_fever", "sunken_eyes", "breathlessness", "sweating", "dehydration", "indigestion", "headache", 
    "yellowish_skin", "dark_urine", "nausea", "loss_of_appetite", "pain_behind_the_eyes", "back_pain", 
    "constipation", "abdominal_pain", "diarrhoea", "mild_fever", "yellow_urine", "yellowing_of_eyes", 
    "acute_liver_failure", "fluid_overload", "swelling_of_stomach", "swelled_lymph_nodes", "malaise", 
    "blurred_and_distorted_vision", "phlegm", "throat_irritation", "redness_of_eyes", "sinus_pressure", 
    "runny_nose", "congestion", "chest_pain", "weakness_in_limbs", "fast_heart_rate", "pain_during_bowel_movements", 
    "pain_in_anal_region", "bloody_stool", "irritation_in_anus", "neck_pain", "dizziness", "cramps", "bruising", 
    "obesity", "swollen_legs", "swollen_blood_vessels", "puffy_face_and_eyes", "enlarged_thyroid", "brittle_nails", 
    "swollen_extremeties", "excessive_hunger", "extra_marital_contacts", "drying_of_lips_and_throat", 
    "slurred_speech", "knee_pain", "hip_joint_pain", "muscle_weakness", "stiff_neck", "swelling_joints", 
    "movement_stiffness", "spinning_movements", "loss_of_balance", "unsteadiness", "weakness_of_one_body_side", 
    "loss_of_smell", "bladder_discomfort", "foul_smell_of_urine", "continuous_feel_of_urine", "passage_of_gases", 
    "internal_itching", "toxic_look_(typhos)", "depression", "irritability", "muscle_pain", "altered_sensorium", 
    "red_spots_over_body", "belly_pain", "abnormal_menstruation", "dischromic_patches", "watering_from_eyes", 
    "increased_appetite", "polyuria", "family_history", "mucoid_sputum", "rusty_sputum", "lack_of_concentration", 
    "visual_disturbances", "receiving_blood_transfusion", "receiving_unsterile_injections", "coma", 
    "stomach_bleeding", "distention_of_abdomen", "history_of_alcohol_consumption", "blood_in_sputum", 
    "prominence_of_veins_on_legs", "palpitations", "painful_walking", "pus_filled_pimples", "blackheads", 
    "scurring", "skin_peeling", "silver_like_dusting", "small_dents_in_nails", "inflammatory_nails", 
    "blister", "red_sore_around_nose", "yellow_crust_ooze"
]

# Disease mapping to symptoms (weights and key indicators)
DISEASE_SYMPTOMS_MAP = {
    "Fungal infection": ["itching", "skin_rash", "nodal_skin_eruptions", "dischromic_patches"],
    "Allergy": ["continuous_sneezing", "shivering", "chills", "watering_from_eyes"],
    "GERD": ["stomach_pain", "acidity", "ulcers_on_tongue", "vomiting", "cough", "chest_pain"],
    "Chronic cholestasis": ["itching", "vomiting", "yellowish_skin", "nausea", "loss_of_appetite", "yellowing_of_eyes"],
    "Drug Reaction": ["itching", "skin_rash", "stomach_pain", "burning_micturition", "spotting_urination"],
    "Peptic ulcer disease": ["vomiting", "indigestion", "loss_of_appetite", "abdominal_pain", "passage_of_gases", "internal_itching"],
    "AIDS": ["muscle_wasting", "patches_in_throat", "high_fever", "extra_marital_contacts"],
    "Diabetes": ["fatigue", "weight_loss", "restlessness", "lethargy", "irregular_sugar_level", "blurred_and_distorted_vision", "obesity", "excessive_hunger", "increased_appetite", "polyuria"],
    "Gastroenteritis": ["vomiting", "sunken_eyes", "dehydration", "diarrhoea"],
    "Bronchial Asthma": ["fatigue", "cough", "high_fever", "breathlessness", "family_history", "mucoid_sputum"],
    "Hypertension": ["headache", "chest_pain", "dizziness", "loss_of_balance", "lack_of_concentration"],
    "Migraine": ["acidity", "indigestion", "headache", "blurred_and_distorted_vision", "excessive_hunger", "stiff_neck", "depression", "irritability", "visual_disturbances"],
    "Cervical spondylosis": ["back_pain", "weakness_in_limbs", "neck_pain", "dizziness", "loss_of_balance"],
    "Paralysis (brain hemorrhage)": ["vomiting", "headache", "weakness_in_limbs", "altered_sensorium"],
    "Jaundice": ["itching", "vomiting", "fatigue", "weight_loss", "high_fever", "yellowish_skin", "dark_urine", "abdominal_pain", "yellowing_of_eyes"],
    "Malaria": ["chills", "vomiting", "high_fever", "sweating", "headache", "nausea", "muscle_pain"],
    "Chicken pox": ["itching", "skin_rash", "fatigue", "high_fever", "headache", "loss_of_appetite", "mild_fever", "swelled_lymph_nodes", "malaise", "red_spots_over_body"],
    "Dengue": ["skin_rash", "chills", "joint_pain", "vomiting", "high_fever", "headache", "nausea", "loss_of_appetite", "pain_behind_the_eyes", "back_pain", "muscle_pain", "red_spots_over_body"],
    "Typhoid": ["chills", "vomiting", "fatigue", "high_fever", "headache", "nausea", "constipation", "abdominal_pain", "diarrhoea", "toxic_look_(typhos)", "belly_pain"],
    "hepatitis A": ["joint_pain", "vomiting", "mild_fever", "yellowish_skin", "dark_urine", "nausea", "loss_of_appetite", "abdominal_pain", "diarrhoea", "yellowing_of_eyes", "muscle_pain"],
    "Hepatitis B": ["itching", "fatigue", "lethargy", "yellowish_skin", "dark_urine", "loss_of_appetite", "abdominal_pain", "yellowing_of_eyes", "receiving_blood_transfusion", "receiving_unsterile_injections"],
    "Hepatitis C": ["fatigue", "yellowish_skin", "loss_of_appetite", "yellowing_of_eyes", "family_history"],
    "Hepatitis D": ["vomiting", "fatigue", "yellowish_skin", "dark_urine", "loss_of_appetite", "abdominal_pain", "yellowing_of_eyes"],
    "Hepatitis E": ["joint_pain", "vomiting", "fatigue", "high_fever", "yellowish_skin", "dark_urine", "nausea", "loss_of_appetite", "abdominal_pain", "diarrhoea", "acute_liver_failure", "yellowing_of_eyes", "stomach_bleeding"],
    "Alcoholic hepatitis": ["vomiting", "yellowish_skin", "abdominal_pain", "swelling_of_stomach", "distention_of_abdomen", "history_of_alcohol_consumption", "fluid_overload"],
    "Tuberculosis": ["chills", "vomiting", "fatigue", "weight_loss", "cough", "high_fever", "breathlessness", "sweating", "loss_of_appetite", "mild_fever", "swelled_lymph_nodes", "malaise", "phlegm", "chest_pain", "blood_in_sputum"],
    "Common Cold": ["continuous_sneezing", "chills", "fatigue", "cough", "high_fever", "headache", "loss_of_appetite", "swelled_lymph_nodes", "malaise", "phlegm", "throat_irritation", "redness_of_eyes", "sinus_pressure", "runny_nose", "congestion", "chest_pain", "muscle_pain"],
    "Pneumonia": ["chills", "fatigue", "cough", "high_fever", "breathlessness", "sweating", "malaise", "phlegm", "chest_pain", "fast_heart_rate", "rusty_sputum"],
    "Dimorphic hemmorhoids(piles)": ["constipation", "pain_during_bowel_movements", "pain_in_anal_region", "bloody_stool", "irritation_in_anus"],
    "Heart attack": ["vomiting", "breathlessness", "sweating", "chest_pain"],
    "Varicose veins": ["fatigue", "cramps", "bruising", "obesity", "swollen_legs", "swollen_blood_vessels", "prominence_of_veins_on_legs"],
    "Hypothyroidism": ["fatigue", "weight_gain", "cold_hands_and_feets", "mood_swings", "lethargy", "dizziness", "puffy_face_and_eyes", "enlarged_thyroid", "brittle_nails", "swollen_extremeties", "depression", "irritability"],
    "Hyperthyroidism": ["fatigue", "weight_loss", "restlessness", "lethargy", "sweating", "diarrhoea", "fast_heart_rate", "excessive_hunger", "muscle_weakness", "irritability", "abnormal_menstruation"],
    "Hypoglycemia": ["vomiting", "fatigue", "anxiety", "sweating", "headache", "nausea", "dizziness", "excessive_hunger", "slurred_speech", "irritability", "palpitations"],
    "Osteoarthristis": ["joint_pain", "neck_pain", "knee_pain", "hip_joint_pain", "swelling_joints", "painful_walking"],
    "Arthritis": ["muscle_weakness", "stiff_neck", "swelling_joints", "movement_stiffness", "painful_walking"],
    "(vertigo) Paroymsal  Positional Vertigo": ["vomiting", "headache", "nausea", "spinning_movements", "loss_of_balance", "unsteadiness"],
    "Acne": ["skin_rash", "pus_filled_pimples", "blackheads", "scurring"],
    "Urinary tract infection": ["burning_micturition", "bladder_discomfort", "foul_smell_of_urine", "continuous_feel_of_urine"],
    "Psoriasis": ["skin_rash", "joint_pain", "skin_peeling", "silver_like_dusting", "small_dents_in_nails", "inflammatory_nails"],
    "Impetigo": ["skin_rash", "high_fever", "blister", "red_sore_around_nose", "yellow_crust_ooze"]
}

# Create metadata dictionary with descriptions, precautions, diets, and risk levels
DISEASE_INFO = {
    "Fungal infection": {
        "description": "A skin infection caused by a fungus, leading to irritation, redness, and flaking of the skin.",
        "precautions": ["Keep skin clean and dry", "Use antifungal creams", "Avoid sharing personal items like towels", "Wear loose clothing"],
        "diet": {"recommend": "Yogurt, garlic, ginger, leafy greens", "avoid": "Sugar, yeast-containing foods, processed carbs"},
        "risk_level": "Low"
    },
    "Allergy": {
        "description": "An immune response to foreign substances like pollen, dust, or certain foods.",
        "precautions": ["Avoid known allergens", "Use antihistamines", "Keep indoor air clean", "Wash hands and face regularly"],
        "diet": {"recommend": "Citrus fruits, berries, green tea, omega-3 rich fish", "avoid": "Dairy, food additives, artificial preservatives"},
        "risk_level": "Low"
    },
    "GERD": {
        "description": "Gastroesophageal reflux disease, where stomach acid flows back into the esophagus, causing heartburn.",
        "precautions": ["Avoid lying down immediately after eating", "Eat smaller meals", "Elevate head while sleeping", "Avoid tight clothing"],
        "diet": {"recommend": "Oatmeal, bananas, melons, lean meats, ginger", "avoid": "Spicy food, caffeine, chocolate, citrus, tomatoes"},
        "risk_level": "Moderate"
    },
    "Chronic cholestasis": {
        "description": "A condition where bile flow from the liver is reduced or stopped, causing jaundice and itching.",
        "precautions": ["Consult a gastroenterologist", "Avoid alcohol completely", "Use skin moisturizers for itching", "Monitor liver functions"],
        "diet": {"recommend": "Fat-soluble vitamins (A, D, E, K), MCT oil, lean proteins", "avoid": "High-fat meals, alcohol, raw shellfish"},
        "risk_level": "High"
    },
    "Drug Reaction": {
        "description": "An adverse reaction to a medication, manifesting as skin rashes or systemic symptoms.",
        "precautions": ["Stop the suspected medication immediately", "Consult your prescribing doctor", "Seek emergency help if breathing is difficult", "Document the drug name for future reference"],
        "diet": {"recommend": "Water (lots of fluids), plain broths, mild fruits", "avoid": "Alcohol, processed foods, potential food allergens"},
        "risk_level": "Moderate"
    },
    "Peptic ulcer disease": {
        "description": "Sores that develop on the lining of the stomach, lower esophagus, or small intestine.",
        "precautions": ["Avoid NSAID painkillers", "Limit alcohol and smoking", "Reduce stress levels", "Eat on a regular schedule"],
        "diet": {"recommend": "Cabbage, broccoli, apples, olive oil, probiotic yogurt", "avoid": "Spicy food, black pepper, caffeine, citrus fruits"},
        "risk_level": "Moderate"
    },
    "AIDS": {
        "description": "Acquired Immunodeficiency Syndrome, a chronic, potentially life-threatening condition caused by HIV.",
        "precautions": ["Take prescribed antiretroviral therapy (ART)", "Practice safe sexual relations", "Avoid raw/undercooked foods", "Regular health checkups"],
        "diet": {"recommend": "High protein foods, eggs, beans, clean cooked vegetables", "avoid": "Unpasteurized dairy, raw eggs, raw meat"},
        "risk_level": "High"
    },
    "Diabetes": {
        "description": "A chronic disease that affects how the body turns food into energy, leading to high blood sugar.",
        "precautions": ["Monitor blood glucose levels regularly", "Take insulin or oral medication", "Exercise daily", "Inspect feet for injuries"],
        "diet": {"recommend": "Fiber-rich whole grains, beans, leafy greens, berries, nuts", "avoid": "Sugary beverages, white bread, processed snacks, high glycemic foods"},
        "risk_level": "High"
    },
    "Gastroenteritis": {
        "description": "Inflammation of the stomach and intestines, typically resulting from bacterial or viral infection, causing vomiting and diarrhea.",
        "precautions": ["Keep hydrated with ORS fluids", "Wash hands thoroughly", "Avoid contact with infected people", "Eat bland foods"],
        "diet": {"recommend": "Bananas, rice, applesauce, toast (BRAT diet), water, broth", "avoid": "Dairy, greasy foods, caffeine, sugar-heavy juices"},
        "risk_level": "Moderate"
    },
    "Bronchial Asthma": {
        "description": "A respiratory condition marked by spasms in the bronchi of the lungs, causing difficulty in breathing.",
        "precautions": ["Use prescribed inhalers", "Avoid dust, pollen, and pet dander", "Avoid sudden temperature changes", "Keep rescue inhaler handy at all times"],
        "diet": {"recommend": "Foods rich in vitamins D and C, magnesium (spinach, seeds), carrots", "avoid": "Sulfites (in dried fruit/wine), processed foods, cold drinks"},
        "risk_level": "High"
    },
    "Hypertension": {
        "description": "High blood pressure, which can lead to severe health complications like heart attack and stroke.",
        "precautions": ["Reduce salt intake in diet", "Exercise regularly", "Manage stress", "Avoid smoking and heavy alcohol consumption"],
        "diet": {"recommend": "DASH diet: leafy greens, berries, skim milk, garlic, olive oil", "avoid": "High-sodium foods, canned soups, pickles, red meat, saturated fats"},
        "risk_level": "High"
    },
    "Migraine": {
        "description": "A neurological condition characterized by intense, debilitating headaches, often accompanied by nausea and light sensitivity.",
        "precautions": ["Identify and avoid triggers (e.g. bright lights, noise)", "Maintain consistent sleep cycles", "Stay well hydrated", "Rest in a dark, quiet room during an attack"],
        "diet": {"recommend": "Magnesium-rich foods (almonds, spinach), ginger tea, water", "avoid": "Aged cheese, chocolate, artificial sweeteners, red wine, MSG"},
        "risk_level": "Moderate"
    },
    "Cervical spondylosis": {
        "description": "Age-related wear and tear affecting the spinal disks in your neck, leading to neck pain and stiffness.",
        "precautions": ["Maintain good posture while sitting", "Perform neck stretching exercises", "Use a supportive neck pillow", "Avoid carrying heavy loads on shoulders"],
        "diet": {"recommend": "Anti-inflammatory foods, ginger, turmeric, calcium-rich foods", "avoid": "Refined sugars, trans fats, processed foods"},
        "risk_level": "Moderate"
    },
    "Paralysis (brain hemorrhage)": {
        "description": "Loss of muscle function in part of the body, caused here by bleeding inside the brain.",
        "precautions": ["Seek immediate emergency medical attention", "Control blood pressure", "Engage in physical therapy as advised", "Do not give oral items if swallowing is impaired"],
        "diet": {"recommend": "Soft or pureed nutrient-dense foods (if swallowing permits), omega-3s", "avoid": "High-sodium foods, saturated fats, refined sugars"},
        "risk_level": "High"
    },
    "Jaundice": {
        "description": "Yellowing of the skin and eyes caused by an excess of pigment bilirubin, indicating liver/bile duct problems.",
        "precautions": ["Get plenty of rest", "Drink warm boiled water", "Avoid oily and heavy foods", "Take liver supplements if prescribed"],
        "diet": {"recommend": "Barley water, fresh fruits, vegetables, green tea, lean protein", "avoid": "Fried food, oil, ghee, butter, heavy spices, alcohol"},
        "risk_level": "High"
    },
    "Malaria": {
        "description": "A serious and sometimes fatal disease spread by infected mosquitoes, causing fever, chills, and flu-like illness.",
        "precautions": ["Take prescribed antimalarial medications", "Use mosquito nets and repellents", "Remove standing water near home", "Wear long sleeves and pants"],
        "diet": {"recommend": "Hydrating fluids, high-calorie foods, boiled rice, soft apples", "avoid": "Spicy, oily foods, high-fiber raw veggies during fever"},
        "risk_level": "High"
    },
    "Chicken pox": {
        "description": "A highly contagious viral infection causing an itchy, blister-like rash on the skin.",
        "precautions": ["Avoid scratching the blisters (causes scarring)", "Isolate to prevent spreading", "Use calamine lotion for itching", "Take lukewarm oatmeal baths"],
        "diet": {"recommend": "Soft, cool, bland foods, water, coconut water", "avoid": "Spicy, salty, acidic foods (can irritate mouth sores)"},
        "risk_level": "Moderate"
    },
    "Dengue": {
        "description": "A mosquito-borne viral disease causing high fever, severe body aches, joint pains, and potential bleeding.",
        "precautions": ["Monitor platelet counts regularly", "Take paracetamol (NOT ibuprofen/aspirin)", "Stay hydrated with electrolyte-rich fluids", "Use mosquito nets"],
        "diet": {"recommend": "Papaya leaf extract, coconut water, fresh juices, pomegranate", "avoid": "Dark-colored foods (mimics bleeding), oily, spicy foods"},
        "risk_level": "High"
    },
    "Typhoid": {
        "description": "A bacterial infection spread through contaminated food and water, causing high fever, weakness, and abdominal pain.",
        "precautions": ["Complete full course of antibiotics", "Drink ONLY boiled/bottled water", "Eat thoroughly cooked hot foods", "Maintain strict hand hygiene"],
        "diet": {"recommend": "Soft rice, porridges, bananas, clear broths, boiled eggs", "avoid": "Raw fruits and vegetables, street foods, spicy/greasy items"},
        "risk_level": "High"
    },
    "hepatitis A": {
        "description": "A highly contagious liver infection caused by the hepatitis A virus, usually spread through contaminated food/water.",
        "precautions": ["Get plenty of rest", "Drink clean, filtered water", "Avoid alcohol and medications toxic to liver", "Avoid sharing meals"],
        "diet": {"recommend": "Frequent small light meals, whole grains, non-fat yogurt, water", "avoid": "Greasy foods, processed meats, alcohol, butter"},
        "risk_level": "Moderate"
    },
    "Hepatitis B": {
        "description": "A serious liver infection caused by the hepatitis B virus, transmitted through blood or bodily fluids.",
        "precautions": ["Consult a specialist for antiviral treatment", "Avoid alcohol", "Do not share needles or personal grooming items", "Vaccinate close contacts"],
        "diet": {"recommend": "Leafy greens, whole grains, nuts, lean proteins", "avoid": "Iron-rich supplements (unless advised), alcohol, saturated fats"},
        "risk_level": "High"
    },
    "Hepatitis C": {
        "description": "An infection caused by the hepatitis C virus that attacks the liver and leads to inflammation, spread through infected blood.",
        "precautions": ["Engage in antiviral therapy", "Avoid alcohol completely", "Do not share razors or toothbrushes", "Monitor liver health"],
        "diet": {"recommend": "Fresh fruits, vegetables, olive oil, beans, green tea", "avoid": "Raw seafood, alcohol, salty processed foods"},
        "risk_level": "High"
    },
    "Hepatitis D": {
        "description": "A liver disease that only occurs in people who are already infected with Hepatitis B, leading to severe liver damage.",
        "precautions": ["Requires specialist care", "Vaccination for Hep B prevents Hep D", "Avoid alcohol", "Regular liver monitoring"],
        "diet": {"recommend": "Bland, low-sodium, nutrient-dense diet, water", "avoid": "Alcohol, high-fat foods, artificial preservatives"},
        "risk_level": "High"
    },
    "Hepatitis E": {
        "description": "A liver infection caused by the Hepatitis E virus, commonly transmitted through contaminated drinking water.",
        "precautions": ["Avoid contaminated water", "Supportive care and rest", "Avoid alcohol", "Extra precaution for pregnant women"],
        "diet": {"recommend": "Clean water, fresh fruit juices, plain rice, clear soups", "avoid": "Alcohol, heavy oils, raw foods, street foods"},
        "risk_level": "High"
    },
    "Alcoholic hepatitis": {
        "description": "Liver inflammation caused by drinking excessive amounts of alcohol over many years.",
        "precautions": ["Stop drinking alcohol IMMEDIATELY", "Nutritional therapy is essential", "Consult a hepatologist", "Regular liver scans"],
        "diet": {"recommend": "High-calorie, nutrient-dense meals, protein-rich foods (if tolerated)", "avoid": "Alcohol, high-sodium foods, saturated fats"},
        "risk_level": "High"
    },
    "Tuberculosis": {
        "description": "A potentially serious infectious bacterial disease that mainly affects the lungs.",
        "precautions": ["Complete the entire 6-month drug regimen", "Wear a mask to prevent spreading", "Ensure good room ventilation", "Avoid public spaces initially"],
        "diet": {"recommend": "High protein, eggs, milk, nuts, vitamin D, green leafy vegetables", "avoid": "Alcohol, tobacco, caffeine, refined white flour products"},
        "risk_level": "High"
    },
    "Common Cold": {
        "description": "A viral infection of the upper respiratory tract, causing runny nose, sore throat, and cough.",
        "precautions": ["Drink plenty of warm fluids", "Wash hands regularly", "Get adequate rest", "Use saline nasal sprays"],
        "diet": {"recommend": "Warm chicken soup, hot herbal tea, honey, ginger, citrus fruits", "avoid": "Cold drinks, dairy (if it increases mucus), sugary items"},
        "risk_level": "Low"
    },
    "Pneumonia": {
        "description": "An infection that inflames the air sacs in one or both lungs, which may fill with fluid or pus.",
        "precautions": ["Take prescribed antibiotics or antivirals", "Get plenty of rest", "Use a humidifier", "Seek immediate help for shortness of breath"],
        "diet": {"recommend": "Warm broths, water, foods rich in Vitamin C, turmeric milk", "avoid": "Cold items, processed foods, carbonated beverages"},
        "risk_level": "High"
    },
    "Dimorphic hemmorhoids(piles)": {
        "description": "Swollen and inflamed veins in the anus and lower rectum, causing discomfort and bleeding during bowel movements.",
        "precautions": ["Avoid straining during bowel movements", "Use a stool softener if needed", "Take warm sitz baths", "Do not sit for prolonged periods"],
        "diet": {"recommend": "High-fiber foods, whole grains, lentils, prunes, plenty of water", "avoid": "Spicy food, processed foods, bakery items, red meat"},
        "risk_level": "Moderate"
    },
    "Heart attack": {
        "description": "A medical emergency where flow of blood to the heart is severely blocked, causing chest pain and damage to heart muscle.",
        "precautions": ["Call emergency medical services immediately", "Chew an aspirin if recommended by medical professionals", "Stay calm and sit down", "Know CPR procedures"],
        "diet": {"recommend": "Omega-3 rich foods, oats, berries, nuts, olive oil", "avoid": "Saturated fats, trans fats, high salt, refined sugar, fast food"},
        "risk_level": "High"
    },
    "Varicose veins": {
        "description": "Gnarled, enlarged veins, most commonly appearing in the legs and feet.",
        "precautions": ["Avoid standing or sitting for long periods", "Elevate legs when resting", "Wear compression stockings", "Exercise regularly to improve circulation"],
        "diet": {"recommend": "High-fiber foods, berries, citrus fruits, onions, garlic (flavonoids)", "avoid": "Salty foods, refined grains, canned goods"},
        "risk_level": "Moderate"
    },
    "Hypothyroidism": {
        "description": "A condition in which the thyroid gland doesn't produce enough thyroid hormone, slowing metabolism.",
        "precautions": ["Take daily thyroid hormone replacement medication", "Monitor hormone levels regularly", "Avoid taking pills with calcium/iron", "Maintain regular sleep patterns"],
        "diet": {"recommend": "Iodized salt, eggs, seafood, Brazil nuts, dairy", "avoid": "Soy products, cruciferous vegetables (raw cabbage/broccoli) in excess, gluten (if sensitive)"},
        "risk_level": "Moderate"
    },
    "Hyperthyroidism": {
        "description": "A condition in which the thyroid gland produces too much thyroid hormone, accelerating metabolism.",
        "precautions": ["Take prescribed antithyroid medications", "Monitor heart rate", "Reduce stress levels", "Protect eyes from irritation/light"],
        "diet": {"recommend": "Cruciferous vegetables (cabbage, broccoli), berries, dairy", "avoid": "Highly iodized foods, seaweed, kelp, excessive caffeine"},
        "risk_level": "Moderate"
    },
    "Hypoglycemia": {
        "description": "A condition characterized by abnormally low blood glucose (sugar) levels, causing shaking, sweating, and confusion.",
        "precautions": ["Carry fast-acting sugar (candy, juice) at all times", "Eat meals on a regular schedule", "Adjust insulin dose as directed by doctor", "Educate family/friends on symptoms"],
        "diet": {"recommend": "Balanced complex carbs, whole grains, nuts, proteins", "avoid": "Skipping meals, simple sugars on empty stomach without protein"},
        "risk_level": "High"
    },
    "Osteoarthristis": {
        "description": "A degenerative joint disease where the cartilage that cushions the ends of bones wears down over time.",
        "precautions": ["Maintain a healthy weight", "Do low-impact exercise (swimming, cycling)", "Use joint supports/braces", "Apply hot/cold packs for pain relief"],
        "diet": {"recommend": "Omega-3 fish oil, ginger, garlic, cherries, green tea", "avoid": "Sugars, trans fats, saturated fats, nightshade vegetables (if trigger)"},
        "risk_level": "Moderate"
    },
    "Arthritis": {
        "description": "Inflammation of one or more joints, causing pain, swelling, and stiffness.",
        "precautions": ["Keep moving with gentle exercises", "Protect joints from strain", "Take anti-inflammatory medications", "Maintain healthy weight"],
        "diet": {"recommend": "Turmeric, ginger, olive oil, leafy greens, walnuts", "avoid": "Processed food, refined flour, sugars, excessive dairy"},
        "risk_level": "Moderate"
    },
    "(vertigo) Paroymsal  Positional Vertigo": {
        "description": "A type of vertigo triggered by specific head movements, causing a spinning sensation and imbalance.",
        "precautions": ["Lie down immediately when spinning occurs", "Avoid sudden head movements", "Perform Epley maneuver (if instructed)", "Do not drive during episodes"],
        "diet": {"recommend": "Stay hydrated, ginger, nuts, whole grains", "avoid": "High-salt foods, caffeine, alcohol, nicotine"},
        "risk_level": "Moderate"
    },
    "Acne": {
        "description": "A skin condition that occurs when hair follicles become plugged with oil and dead skin cells, causing pimples.",
        "precautions": ["Wash face twice daily with mild cleanser", "Avoid touching or squeezing pimples", "Use non-comedogenic makeup", "Keep hair clean and off face"],
        "diet": {"recommend": "Zinc-rich foods, nuts, legumes, orange/yellow fruits, water", "avoid": "Skim milk, high-glycemic sweet foods, deep fried items"},
        "risk_level": "Low"
    },
    "Urinary tract infection": {
        "description": "An infection in any part of the urinary system, most commonly the bladder and urethra.",
        "precautions": ["Drink plenty of water", "Wipe from front to back after using toilet", "Urinate shortly after intercourse", "Avoid irritating feminine products"],
        "diet": {"recommend": "Unsweetened cranberry juice, water, probiotic yogurt", "avoid": "Spicy food, alcohol, caffeine, carbonated drinks"},
        "risk_level": "Moderate"
    },
    "Psoriasis": {
        "description": "A skin disease that causes red, itchy scaly patches, most commonly on the knees, elbows, trunk, and scalp.",
        "precautions": ["Moisturize skin daily", "Get moderate sun exposure", "Avoid skin injuries and cuts", "Identify and manage stress triggers"],
        "diet": {"recommend": "Fatty fish (salmon, tuna), olive oil, avocados, carrots", "avoid": "Red meat, dairy, gluten, alcohol, nightshades (tomatoes)"},
        "risk_level": "Moderate"
    },
    "Impetigo": {
        "description": "A highly contagious bacterial skin infection, causing sores and crusts on the face and hands.",
        "precautions": ["Wash sores gently with soap and water", "Apply prescribed antibiotic ointment", "Avoid touching sores", "Wash hands, clothes, and towels daily"],
        "diet": {"recommend": "High vitamin C foods, garlic, onion, water", "avoid": "Sugary snacks, dairy (if it increases inflammation)"},
        "risk_level": "Moderate"
    }
}

def generate_csv_dataset():
    """
    Generate a balanced CSV dataset matching the 41 diseases and their symptom rules.
    We will generate 120 samples for each of the 41 diseases (total: 4920 samples).
    """
    data = []
    
    np.random.seed(42)
    
    for disease, symptoms_list in DISEASE_SYMPTOMS_MAP.items():
        # Get symptoms index list
        for _ in range(120):
            # Create a row of zeros
            row = {symptom: 0 for symptom in SYMPTOMS}
            row["Disease"] = disease
            
            # Select key symptoms with high probability (0.75 to 0.95)
            for sym in symptoms_list:
                if sym in row:
                    row[sym] = 1 if np.random.rand() < 0.90 else 0
                    
            # Add some random noise symptoms (low probability, e.g. 0.01)
            for sym in SYMPTOMS:
                if sym not in symptoms_list:
                    if np.random.rand() < 0.01:
                        row[sym] = 1
                        
            # Ensure at least 1 key symptom is active
            active_keys = [sym for sym in symptoms_list if row[sym] == 1]
            if len(active_keys) == 0 and len(symptoms_list) > 0:
                row[symptoms_list[0]] = 1
                
            data.append(row)
            
    df = pd.DataFrame(data)
    # Shuffle the dataset
    df = df.sample(frac=1).reset_index(drop=True)
    
    # Save raw dataset
    df.to_csv(os.path.join(os.path.dirname(__file__), "disease_dataset.csv"), index=False)
    print(f"Dataset generated with shape: {df.shape}")

def save_metadata():
    """
    Save the disease metadata JSON file.
    """
    with open(os.path.join(os.path.dirname(__file__), "disease_info.json"), "w") as f:
        json.dump(DISEASE_INFO, f, indent=4)
    print("Disease metadata saved.")

if __name__ == "__main__":
    generate_csv_dataset()
    save_metadata()
