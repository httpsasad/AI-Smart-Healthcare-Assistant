import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.chatbot import MedicalChatbot

def test_chatbot_greeting():
    bot = MedicalChatbot()
    response = bot.get_response("hello doctor")
    assert "Hello! I am your AI Medical Assistant" in response

def test_chatbot_english_symptoms():
    bot = MedicalChatbot()
    response = bot.get_response("I have a high fever, cough, and fatigue")
    assert "Symptom Analysis & Information Retrieval" in response or "fever" in response.lower()

def test_chatbot_roman_urdu_symptoms():
    bot = MedicalChatbot()
    response = bot.get_response("mujhe sar me dard aur bukhar hai")
    assert "Symptom Analysis" in response or "headache" in response.lower() or "fever" in response.lower()
