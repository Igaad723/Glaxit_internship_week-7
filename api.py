from fastapi import FastAPI
from pydantic import BaseModel

from helper import clean_text
from main.model import get_sentiment

app = FastAPI()


class Post(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "Sentiment API is running."
    }


@app.post("/predict")
def predict(post: Post):

    text = clean_text(post.text)

    sentiment = get_sentiment(text)

    return {
        "post": text,
        "sentiment": sentiment
    }