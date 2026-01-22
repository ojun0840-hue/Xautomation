"""
X自動投稿システム - メイン処理
心理学記事を取得 → 先輩くん風に変換 → Xに投稿
"""
import sys
from pathlib import Path

# srcディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv
from rss_fetcher import fetch_random_article
from content_generator import generate_post, generate_post_without_article
from x_poster import post_tweet


def main():
    """メイン処理"""
    # 環境変数を読み込み
    load_dotenv()

    print("=" * 50)
    print("X Auto Post System - 先輩くん")
    print("=" * 50)

    # 1. RSS から記事を取得
    print("\n[1/3] Fetching article from RSS feeds...")
    article = fetch_random_article()

    # 2. コンテンツを生成
    print("[2/3] Generating post content...")
    if article:
        print(f"  Source: {article.get('source_name', 'Unknown')}")
        print(f"  Article: {article.get('title', 'No title')[:50]}...")
        post_text = generate_post(article)
    else:
        print("  No article found, generating without reference...")
        post_text = generate_post_without_article()

    print(f"\n  Generated post ({len(post_text)} chars):")
    print(f"  '{post_text}'")

    # 3. Xに投稿
    print("\n[3/3] Posting to X...")
    result = post_tweet(post_text)

    if result["success"]:
        print(f"\n  Posted successfully!")
        print(f"  Tweet ID: {result['tweet_id']}")
    else:
        print(f"\n  Failed to post: {result.get('error', 'Unknown error')}")
        sys.exit(1)

    print("\n" + "=" * 50)
    print("Done!")
    print("=" * 50)


if __name__ == "__main__":
    main()
