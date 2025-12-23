from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pyshorteners

app = FastAPI(title="Basic URL Shortener API")

class URLRequest(BaseModel):
    long_url: str

class URLResponse(BaseModel):
    original_url: str
    shortened_url: str


def shorten_url(long_url: str) -> str:
    try:
        shortener = pyshorteners.Shortener()
        return shortener.tinyurl.short(long_url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/shorten", response_model=URLResponse)
def shorten(request: URLRequest):
    short_url = shorten_url(request.long_url)
    return {
        "original_url": request.long_url,
        "shortened_url": short_url
    }
