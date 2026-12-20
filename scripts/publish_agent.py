import datetime
import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

topic = "Best heat-tolerant flowers to grow from seed in tropical climates"

prompt = f"""
Write an original, helpful, SEO-friendly HTML article (body content only, no <html>/<body> tags) for a horticulture guide website about: "{topic}".
Use HTML tags only—no Markdown asterisks (*) or backticks.
Include:
- An engaging <h1> title
- Clear <h2> and <h3> subheadings
- Practical planting steps and a short FAQ section
- A helpful tone written for home gardeners.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

article_html = response.text.replace("```html", "").replace("```", "").strip()
slug = datetime.date.today().isoformat() + "-heat-tolerant-flowers"

os.makedirs("posts", exist_ok=True)
with open(f"posts/{slug}.html", "w", encoding="utf-8") as f:
    f.write(article_html)

print(f"Draft saved to posts/{slug}.html")
