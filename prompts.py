def article_prompt(topic: str):
    return f"""
Write a detailed academic article on: {topic}.
Include introduction, explanation, and conclusion.
Use simple academic language.
"""


def summary_prompt(text: str):
    return f"""
Summarize the following text into clear bullet points:

{text}
"""


def rewrite_prompt(text: str):
    return f"""
Rewrite the following text in a formal academic tone:

{text}
"""


def email_prompt(topic: str):
    return f"""
Write a professional email about: {topic}.
Include subject, body, and closing.
"""