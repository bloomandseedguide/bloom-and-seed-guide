import datetime
import os
import re
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

topic = "How to start marigold seeds and manage common garden pests"
slug = datetime.date.today().isoformat() + "-marigold-seed-starting"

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

article_html = (
    response.text.replace("```html", "")
    .replace("```", "")
    .strip()
)

title_match = re.search(r"<h1[^>]*>(.*?)</h1>", article_html, re.IGNORECASE | re.DOTALL)
page_title = re.sub(r"<[^>]+>", "", title_match.group(1)).strip() if title_match else topic

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{page_title} | Bloom &amp; Seed Guide</title>
  <link rel="stylesheet" href="../style.css">
</head>
<body>
  <header><nav><a class="logo" href="../index.html">Bloom &amp; Seed Guide</a><div><a href="../index.html">Guides</a><a href="../about.html">About</a><a href="../contact.html">Contact</a></div></nav></header>
  <main class="article">
{article_html}
  </main>
  <footer class="site-footer">
    &copy; 2026 Bloom &amp; Seed Guide &middot;
    <a href="../about.html">About</a> &middot;
    <a href="../contact.html">Contact</a> &middot;
    <a href="../privacy-policy.html">Privacy Policy</a>
  </footer>
</body>
</html>
"""

os.makedirs("posts", exist_ok=True)
output_path = f"posts/{slug}.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(full_html)

print(f"Published wrapped post to {output_path}")
