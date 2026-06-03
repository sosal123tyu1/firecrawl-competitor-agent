# AI Competitor Intelligence Agent

An autonomous agent that monitors competitor websites, extracts key changes (pricing, features, news), and generates structured intelligence reports using Firecrawl and LLMs.

## Features
- **Deep Crawl:** Uses Firecrawl to map and scrape competitor sites.
- **AI Analysis:** Identifies what's actually new or changed using OpenAI/Anthropic.
- **Structured Output:** Delivers data in clean Markdown/JSON.
- **Smart Filtering:** Ignores noise like CSS changes or footer updates.

## Setup
1. Copy `.env.example` to `.env`
2. Fill in your `FIRECRAWL_API_KEY` and `OPENAI_API_KEY`.
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python main.py`
