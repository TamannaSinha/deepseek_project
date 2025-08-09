from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from textblob import TextBlob

app = FastAPI(title="DeepSeek — Meme Sentiment Prototype")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    mode: str = "text"
    text: str = ""
    image_url: str = ""

@app.get("/")
def read_root():
    return {"status":"ok","service":"DeepSeek Meme Sentiment (prototype)"}

@app.post("/analyze")
def analyze(req: AnalyzeRequest):
    if req.mode == "text":
        txt = (req.text or "").strip()
        if not txt:
            return {"error":"no text received"}
        polarity = TextBlob(txt).sentiment.polarity
        if polarity > 0.1:
            label = "POSITIVE"
        elif polarity < -0.1:
            label = "NEGATIVE"
        else:
            label = "NEUTRAL"
        return {"mode":"text", "label": label, "score": round(float(polarity), 4), "text": txt}
    return {"mode": req.mode, "label": "UNKNOWN", "score": 0.0}
