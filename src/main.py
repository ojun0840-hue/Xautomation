"""
X自動投稿システム - メイン処理
心理学記事を取得 → 先輩くん風に変換 → Xに投稿
"""
import sys
import time
from pathlib import Path

# srcディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv
from rss_fetcher import fetch_random_article
from content_generator import generate_post, generate_post_without_article
from x_poster import post_tweet

# 1回の実行で投稿する数
POST_COUNT = 5

# 投稿間の待機時間（秒）
POST_INTERVAL = 60


def post_single():
    """1件投稿する"""
    # RSS から記事を取得
    article = fetch_random_article()

    # コンテンツを生成
    if article:
        print(f"  Source: {article.get('source_name', 'Unknown')}")
        print(f"  Article: {article.get('title', 'No title')[:50]}...")
        post_text = generate_post(article)
    else:
        print("  No article found, generating without reference...")
        post_text = generate_post_without_article()

    print(f"  Generated ({len(post_text)} chars): {post_text[:50]}...")

    # Xに投稿
    result = post_tweet(post_text)
    return result


def main():
    """メイン処理 - 5件投稿"""
    # 環境変数を読み込み
    load_dotenv()

    print("=" * 50)
    print("X Auto Post System - 先輩くん")
    print(f"Posting {POST_COUNT} tweets...")
    print("=" * 50)

    success_count = 0
    fail_count = 0

    for i in range(POST_COUNT):
        print(f"\n[{i+1}/{POST_COUNT}] Creating post...")

        result = post_single()

        if result["success"]:
            print(f"  Posted! Tweet ID: {result['tweet_id']}")
            success_count += 1
        else:
            print(f"  Failed: {result.get('error', 'Unknown error')}")
            fail_count += 1

        # 最後の投稿以外は待機
        if i < POST_COUNT - 1:
            print(f"  Waiting {POST_INTERVAL} seconds...")
            time.sleep(POST_INTERVAL)

    print("\n" + "=" * 50)
    print(f"Done! Success: {success_count}, Failed: {fail_count}")
    print("=" * 50)

    if fail_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
