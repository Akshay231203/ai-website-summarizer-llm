import ollama
from scraper import Website

MODEL = "gemma3:1b"

system_prompt = """
You are an assistant that analyzes website content
and provides a clean summary. Ignore menus,
navigation bars and advertisements.
Respond in simple English.
"""

def user_prompt_for(website):
    user_prompt = f"Website title: {website.title}\n\n"
    user_prompt += "Summarize the following content:\n\n"
    user_prompt += website.text[:12000]   # prevent token overflow
    return user_prompt

def summarize(url):
    website = Website(url)

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt_for(website)}
        ]
    )

    return response['message']['content']