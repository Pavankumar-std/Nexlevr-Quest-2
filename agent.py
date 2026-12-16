
import feedparser
import litellm
from datetime import datetime
from pathlib import Path

# Connect to local Qwen model
MODEL = "ollama_chat/qwen2.5:7b"
API_BASE = "http://127.0.0.1:11434"

# Five technology news RSS feeds
RSS_FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "MIT Technology Review": "https://www.technologyreview.com/feed/",
    "Google AI Blog": "https://blog.research.google/feeds/posts/default",
    "Hugging Face": "https://huggingface.co/blog/feed.xml",
    "The Verge": "https://www.theverge.com/rss/index.xml",
}


def fetch_technology_news():
    """Collect one recent article from each RSS source."""
    articles = []

    for source, url in RSS_FEEDS.items():
        try:
            feed = feedparser.parse(url)

            if not feed.entries:
                print(f"Warning: No articles found: {source}")
                continue

            entry = feed.entries[0]

            articles.append({
                "source": source,
                "title": entry.get("title", "No title"),
                "summary": entry.get("summary", "No summary")[:300],
                "link": entry.get("link", ""),
            })

            print(f"Collected: {source}")

        except Exception as error:
            print(f"Error reading {source}: {error}")

    return articles


def generate_digest(articles):
    """Use Qwen to create five digest bullets."""

    if not articles:
        return "No news articles were collected. Please try again."

    news_text = ""

    for article in articles:
        news_text += (
            f"\nSource: {article['source']}"
            f"\nTitle: {article['title']}"
            f"\nSummary: {article['summary']}"
            f"\nURL: {article['link']}\n"
        )

    prompt = f"""
You are a technology trends research assistant.

Today's date: {datetime.now().strftime("%d %B %Y")}

Analyze these collected news articles:

{news_text}

Create exactly FIVE numbered digest bullets.

For each bullet include:
1. Trend or news headline.
2. Short explanation.
3. One practical social media post idea for a technology brand.
4. Original source name and URL.

Rules:
- Use only the supplied article information.
- Never invent facts or URLs.
- Keep the language simple and useful.
- If fewer than five articles were collected,
  clearly mention that and do not invent extra articles.
"""

    response = litellm.completion(
        model=MODEL,
        api_base=API_BASE,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=1200,
        timeout=240,
    )

    return response.choices[0].message.content


def main():
    today = datetime.now().strftime("%d-%m-%Y")

    print("\n================================")
    print("   DAILY TECHNOLOGY DIGEST")
    print("   Date:", today)
    print("================================\n")

    print("Reading five RSS feeds...\n")
    articles = fetch_technology_news()

    print(f"\nCollected {len(articles)} articles.")
    print("\nGenerating digest with Qwen...\n")

    digest = generate_digest(articles)

    print("\n========== FINAL DIGEST ==========\n")
    print(digest)

    # Save the digest automatically
    output_file = Path(__file__).parent / f"digest_{today}.md"

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("# Daily Technology Trends Digest\n\n")
        file.write(f"Date: {today}\n\n")
        file.write(digest)

    print(f"\nDigest saved successfully: {output_file.name}")


if __name__ == "__main__":
    main()
