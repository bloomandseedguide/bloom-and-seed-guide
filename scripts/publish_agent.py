import datetime
import html
import os
import re
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

SITE_URL = os.environ.get("SITE_URL", "https://bloomandseedguide.com").rstrip("/")
GA_MEASUREMENT_ID = os.environ.get("GA_MEASUREMENT_ID", "G-FHEW6SP6K1").strip()

topic = os.environ.get("POST_TOPIC", "").strip() or "How to harden off flower seedlings before transplanting"
category = os.environ.get("POST_CATEGORY", "").strip() or "Seed Starting"
read_time = os.environ.get("POST_READ_TIME", "").strip() or "4 min read"

# Auto-build a clean URL slug from the topic
clean_slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
slug = f"{datetime.date.today().isoformat()}-{clean_slug}"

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

first_p_match = re.search(r"<p[^>]*>(.*?)</p>", article_html, re.IGNORECASE | re.DOTALL)
raw_summary = re.sub(r"<[^>]+>", "", first_p_match.group(1)).strip() if first_p_match else topic
summary = (raw_summary[:157].rsplit(" ", 1)[0] + "...") if len(raw_summary) > 160 else raw_summary

post_href = f"posts/{slug}.html"
post_url = f"{SITE_URL}/{post_href}"

esc_title = html.escape(page_title)
esc_title_attr = html.escape(page_title.lower())
esc_category = html.escape(category)
esc_summary = html.escape(summary)
esc_url = html.escape(post_url)
esc_ga_id = html.escape(GA_MEASUREMENT_ID)

category_slug = re.sub(r"[^a-z0-9]+", "-", category.lower()).strip("-") or "general"
esc_category_slug = html.escape(category_slug)

ga_snippet = ""
if esc_ga_id:
    ga_snippet = f"""
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={esc_ga_id}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());

    gtag('config', '{esc_ga_id}');
  </script>"""

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc_title} | Bloom &amp; Seed Guide</title>
  <meta name="description" content="{esc_summary}">
  <link rel="canonical" href="{esc_url}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{esc_title} | Bloom &amp; Seed Guide">
  <meta property="og:description" content="{esc_summary}">
  <meta property="og:url" content="{esc_url}">
  <link rel="stylesheet" href="../style.css">{ga_snippet}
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
with open
