from transformers import pipeline
from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Use supported task
# generator = pipeline(
#     "text-generation",
#     model="google/flan-t5-base"
# )


def generate_response(prompt: str):
    try:
        # result = generator(
        #     prompt,
        #     max_length=256,
        #     do_sample=True,
        #     temperature=0.7
        # )
        completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": prompt}
    ],
    temperature=1,
    max_tokens=1024,
)
        return completion.choices[0].message.content

    except Exception as e:
        return f"ERROR: {str(e)}"