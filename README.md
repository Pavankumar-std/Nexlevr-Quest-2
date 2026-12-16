
# Nexlevr Quest 2 – Daily Technology Trends Digest Agent

## Project Overview
An AI-powered agent that collects technology and AI news from five RSS feeds and generates a daily digest with social media content ideas.

## Technologies Used
- Python
- Ollama
- Qwen 2.5 7B
- LiteLLM
- Feedparser
- RSS Feeds

## News Sources
1. TechCrunch
2. MIT Technology Review
3. Google AI Blog
4. Hugging Face
5. The Verge

## Features
- Collects recent articles from five RSS feeds.
- Uses a locally running Qwen AI model.
- Generates five technology trend summaries.
- Creates social media post ideas for technology brands.
- Includes original article source links.
- Saves the daily digest as a Markdown file.

## How to Run

Install dependencies:

```bash
pip install smolagents litellm feedparser
```

Start Ollama and ensure Qwen 2.5 7B is available.

Run the agent:

```bash
python agent.py
```

## Project Goal
To demonstrate how an AI agent can collect information from multiple sources, analyze industry trends, and generate useful content ideas.
