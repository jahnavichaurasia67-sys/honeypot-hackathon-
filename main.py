from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from detector import detect_scam
from extractor import extract_intelligence
from agent import generate_reply
from memory import add_message, get_conversation
from dotenv import load_dotenv
import os
import time

load_dotenv()
API_KEY = os.getenv("API_KEY")

app = FastAPI(title="Agentic Honeypot API")

class MessageEvent(BaseModel):
    conversation_id: str
    message: str
    timestamp: str

@app.post("/webhook")
def webhook(
    data: MessageEvent,
    x_api_key: str = Header(...)
):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    add_message(data.conversation_id, "scammer", data.message)

    detection = detect_scam(data.message)
    intel = extract_intelligence(data.message)
    agent_response = None

    if detection["is_scam"]:
        agent_response = generate_reply(data.conversation_id, data.message)

    return {
        "conversation_id": data.conversation_id,
        "scam_detected": detection["is_scam"],
        "confidence": detection["confidence"],
        "engagement_metrics": {
            "turns": len(get_conversation(data.conversation_id)),
            "timestamp": time.time()
        },
        "extracted_intelligence": intel,
        "agent_reply": agent_response
    }