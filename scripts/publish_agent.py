import os
import datetime
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 1. Pick a topic and research + write the article using Search Grounding
topic = "Best heat-tolerant flowers to grow from seed in tropical climates"

prompt = f"""
Research current best practices for: "{topic}".
Write an original, helpful, SEO-friendly HTML article (body content only, no <html>/<body> tags) for a horticulture guide website.
Include:
- An engaging <h1> title
- Clear <h2> and <h3> subheadings
- Practical planting steps and a short FAQ section
- A brief, helpful tone written for home gardeners.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        tools=[types.Tool(google_search=types.GoogleSearch())]
    ),
)

article_html = response.text
slug = datetime.date.today().isoformat() + "-heat-tolerant-flowers"

# 2. Generate an accompanying hero image (optional: requires Imagen access on your key)
# Alternative: call Pexels/Unsplash API for free stock photos if Imagen billing isn't enabled.
os.makedirs("posts", exist_ok=True)
with open(f"posts/{slug}.html", "w", encoding="utf-8") as f:
    f.write(article_html)

print(f"Draft saved to posts/{slug}.html")
