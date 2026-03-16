from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from discover_peers import peers
from message_client import send_message

app = FastAPI()

# Enable CORS for Flutter Web
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

messages = []

class Message(BaseModel):
    text: str


@app.get("/")
def home():
    return {"status": "Open Peer Chat API running"}


@app.get("/messages")
def get_messages():
    return {"messages": messages}


@app.post("/send")
def send_message(msg: Message):
    messages.append(msg.text)
    return {"status": "sent", "message": msg.text}


@app.get("/peers")
def get_peers():
    return peers


@app.post("/send_peer")
def send_peer_message(ip: str, message: str):

    send_message(ip, 9000, message)

    return {"status": "sent to peer"}