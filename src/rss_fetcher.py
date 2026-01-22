"""
RSS フィード取得モジュール
心理学・認知行動療法関連の記事を取得する
"""
import feedparser
import yaml
import random
from pathlib import Path


def load_rss_sources() -> list[dict]:
    """RSSソース設定を読み込む"""
    config_path = Path(__file__).parent.parent / "config" / "rss_sources.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config.get("sources", [])


def fetch_articles_from_feed(feed_url: str, max_articles: int = 5) -> list[dict]:
    """単一のRSSフィードから記事を取得"""
    try:
        feed = feedparser.parse(feed_url)
        articles = []
        for entry in feed.entries[:max_articles]:
            articles.append({
                "title": entry.get("title", ""),
                "summary": entry.get("summary", entry.get("description", "")),
                "link": entry.get("link", ""),
            })
        return articles
    except Exception as e:
        print(f"Error fetching {feed_url}: {e}")
        return []


def fetch_random_article() -> dict | None:
    """全RSSソースからランダムに1記事を取得"""
    sources = load_rss_sources()
    if not sources:
        return None

    # 全ソースから記事を収集
    all_articles = []
    for source in sources:
        articles = fetch_articles_from_feed(source["url"], max_articles=10)
        for article in articles:
            article["source_name"] = source.get("name", "Unknown")
            article["source_category"] = source.get("category", "psychology")
        all_articles.extend(articles)

    if not all_articles:
        return None

    return random.choice(all_articles)


if __name__ == "__main__":
    # テスト実行
    article = fetch_random_article()
    if article:
        print(f"Title: {article['title']}")
        print(f"Source: {article['source_name']}")
        print(f"Summary: {article['summary'][:200]}...")
    else:
        print("No articles found")
