from fastapi import FastAPI
from models import PromptRequest
from ai_engine import generate_response
from prompts import (
    article_prompt,
    summary_prompt,
    rewrite_prompt,
    email_prompt
)

app = FastAPI(
    title="Hugging Face GenAI API",
    description="AI Content Generation System (Free Version)",
    version="1.0"
)


@app.get("/")
def home():
    return {"message": "HF GenAI API is running"}

@app.post("/generate")
def generate(request: PromptRequest):

    if request.mode == "article":
        prompt = article_prompt(request.prompt)

    elif request.mode == "summary":
        prompt = summary_prompt(request.prompt)

    elif request.mode == "rewrite":
        prompt = rewrite_prompt(request.prompt)

    elif request.mode == "email":
        prompt = email_prompt(request.prompt)

    else:
        return {"error": "Invalid mode selected"}

    output = generate_response(prompt)

    return {
        "input": request.prompt,
        "mode": request.mode,
        "output": output
    }