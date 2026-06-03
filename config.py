import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    COMPETITOR_URLS = os.getenv("COMPETITOR_URLS", "").split(",")
    CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL_HOURS", 24))
