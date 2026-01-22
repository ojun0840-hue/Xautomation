"""
X (Twitter) 投稿モジュール
tweepyを使用してXに投稿する
"""
import os
import tweepy


def get_client() -> tweepy.Client:
    """X API クライアントを取得"""
    api_key = os.getenv("X_API_KEY")
    api_secret = os.getenv("X_API_SECRET")
    access_token = os.getenv("X_ACCESS_TOKEN")
    access_token_secret = os.getenv("X_ACCESS_TOKEN_SECRET")

    if not all([api_key, api_secret, access_token, access_token_secret]):
        raise ValueError("X API credentials are not set in environment variables")

    client = tweepy.Client(
        consumer_key=api_key,
        consumer_secret=api_secret,
        access_token=access_token,
        access_token_secret=access_token_secret,
    )
    return client


def post_tweet(text: str) -> dict:
    """
    Xに投稿する

    Args:
        text: 投稿するテキスト（140文字以内推奨）

    Returns:
        投稿結果の辞書
    """
    client = get_client()

    try:
        response = client.create_tweet(text=text)
        tweet_id = response.data["id"]
        print(f"Successfully posted tweet: {tweet_id}")
        return {
            "success": True,
            "tweet_id": tweet_id,
            "text": text,
        }
    except tweepy.TweepyException as e:
        print(f"Error posting tweet: {e}")
        return {
            "success": False,
            "error": str(e),
            "text": text,
        }


if __name__ == "__main__":
    # テスト実行（実際には投稿しない）
    from dotenv import load_dotenv
    load_dotenv()

    print("X Poster module loaded successfully")
    print("To test posting, call post_tweet() with your text")
