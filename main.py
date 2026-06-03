from firecrawl import FirecrawlApp
from openai import OpenAI
from config import Config
from pydantic import BaseModel
from typing import List, Optional
import json

class CompetitorUpdate(BaseModel):
    category: str
    summary: str
    impact_level: str
    source_url: str

class IntelReport(BaseModel):
    competitor_name: str
    updates: List[CompetitorUpdate]
    overall_sentiment: str

class IntelAgent:
    def __init__(self):
        self.firecrawl = FirecrawlApp(api_key=Config.FIRECRAWL_API_KEY)
        self.openai = OpenAI(api_key=Config.OPENAI_API_KEY)

    def scrape_competitor(self, url: str):
        # Using Firecrawl to get clean markdown
        scrape_result = self.firecrawl.scrape_url(url, params={'formats': ['markdown']})
        return scrape_result.get('markdown', "")

    def analyze_content(self, competitor_name: str, content: str) -> IntelReport:
        prompt = f"""
        Analyze the following markdown content from competitor website: {competitor_name}.
        Identify key business changes: pricing updates, new features, new blog posts, or partnership announcements.
        Ignore technical noise or minor UI changes.
        
        Content:
        {content[:15000]} # Truncate to fit context if needed
        """
        
        response = self.openai.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a professional business intelligence analyst."},
                {"role": "user", "content": prompt}
            ],
            response_format=IntelReport
        )
        return response.choices[0].message.parsed

    def run(self):
        reports = []
        for url in Config.COMPETITOR_URLS:
            if not url: continue
            print(f"Scraping {url}...")
            content = self.scrape_competitor(url)
            print(f"Analyzing {url}...")
            report = self.analyze_content(url, content)
            reports.append(report)
        
        return reports

if __name__ == "__main__":
    agent = IntelAgent()
    results = agent.run()
    for r in results:
        print(f"\n--- Report for {r.competitor_name} ---")
        print(f"Sentiment: {r.overall_sentiment}")
        for up in r.updates:
            print(f"[{up.category}] {up.summary} (Impact: {up.impact_level})")
