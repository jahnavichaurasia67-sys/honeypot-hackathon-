import google.generativeai as genai
import os
from dotenv import load_dotenv
from memory import get_conversation, add_message

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("models/gemini-1.5-flash")

def generate_reply(conversation_id, scammer_message):
    history = get_conversation(conversation_id)

    prompt = (
        "You are a real human user.\n"
        "You do NOT know this is a scam.\n"
        "You are polite, slightly confused, cooperative.\n"
        "Never accuse. Never mention scam detection.\n\n"
        "Conversation so far:\n"
    )

    for msg in history:
        role = "Scammer" if msg["role"] == "scammer" else "You"
        prompt += f"{role}: {msg['message']}\n"

    prompt += f"\nScammer: {scammer_message}\nYou:"

    response = model.generate_content(prompt)
    reply = response.text.strip()

    add_message(conversation_id, "agent", reply)
    return reply