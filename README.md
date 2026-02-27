# AI Website Summarizer (Local LLM using Ollama + Gemma)

An offline AI-powered web content analyzer that extracts webpage text and generates a human-readable summary using a locally hosted Large Language Model.

## Features
- Scrapes and cleans website HTML
- Removes navigation menus, scripts and ads
- Extracts meaningful article content
- Summarizes using local LLM (Gemma via Ollama)
- Works completely offline (no OpenAI API required)

## Tech Stack
- Python
- BeautifulSoup
- Requests
- Ollama
- Gemma LLM

## How to Run

1. Install Ollama
2. Pull the model:
   ollama pull gemma

3. Install dependencies:
   pip install -r requirements.txt

4. Run:
   python main.py

5. Enter any website URL.

## Example Use Cases
- Research summarization
- Automated article reading
- Dataset preparation for NLP
- Competitive website analysis
