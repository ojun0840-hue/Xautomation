"""
コンテンツ生成モジュール
Gemini APIを使用して、心理学記事を「先輩くん」風の恋愛ノウハウに変換する
"""
import os
from pathlib import Path
import google.generativeai as genai


def load_posting_rules() -> str:
    """投稿ルールを読み込む"""
    rules_path = Path(__file__).parent.parent / "config" / "posting_rules.md"
    with open(rules_path, "r", encoding="utf-8") as f:
        return f.read()


def setup_gemini():
    """Gemini APIをセットアップ"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set")
    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.0-flash")


def generate_post(article: dict) -> str:
    """
    心理学記事を元に、先輩くん風の投稿を生成する

    Args:
        article: RSSから取得した記事情報
            - title: 記事タイトル
            - summary: 記事概要
            - source_name: ソース名

    Returns:
        140文字以内の投稿テキスト
    """
    model = setup_gemini()
    posting_rules = load_posting_rules()

    prompt = f"""あなたは「先輩くん」というキャラクターとしてX(Twitter)に投稿するコンテンツを作成します。

## 投稿ルール
{posting_rules}

## 参考にする心理学記事
タイトル: {article.get('title', '')}
概要: {article.get('summary', '')}

## 指示
上記の心理学記事の知見を参考に、「先輩くん」として男性向け恋愛アドバイスの投稿を1つ作成してください。

重要なルール:
1. 必ず140文字以内に収めること（これは絶対条件）
2. 記事の内容をそのまま使わず、恋愛・人間関係の文脈に変換すること
3. 「～しろ」「～だ」「～するな」という断定・命令口調を使うこと
4. 心理学的根拠に基づいた具体的なアドバイスにすること
5. 女性を批判する内容は絶対に書かないこと
6. ハッシュタグは不要

投稿文のみを出力してください。説明や補足は不要です。
"""

    response = model.generate_content(prompt)
    post_text = response.text.strip()

    # 140文字を超えていたら再生成を試みる
    if len(post_text) > 140:
        retry_prompt = f"""以下の文章を140文字以内に短縮してください。意味とトーンは維持してください。

{post_text}

短縮した文章のみを出力してください。"""
        response = model.generate_content(retry_prompt)
        post_text = response.text.strip()

    # それでも超えていたら強制的に切り詰め
    if len(post_text) > 140:
        post_text = post_text[:137] + "..."

    return post_text


def generate_post_without_article() -> str:
    """
    記事なしで、先輩くん風の投稿を生成する（フォールバック用）
    """
    model = setup_gemini()
    posting_rules = load_posting_rules()

    prompt = f"""あなたは「先輩くん」というキャラクターとしてX(Twitter)に投稿するコンテンツを作成します。

## 投稿ルール
{posting_rules}

## 指示
認知行動療法・心理学の知見を活用した、男性向け恋愛アドバイスの投稿を1つ作成してください。

重要なルール:
1. 必ず140文字以内に収めること（これは絶対条件）
2. 「～しろ」「～だ」「～するな」という断定・命令口調を使うこと
3. 心理学的根拠に基づいた具体的なアドバイスにすること
4. 女性を批判する内容は絶対に書かないこと
5. ハッシュタグは不要

以下のトピックからランダムに1つ選んで書いてください:
- 認知の歪みと恋愛
- アタッチメントスタイル
- 自己肯定感と恋愛
- コミュニケーションスキル
- 感情のコントロール
- 信頼関係の構築
- 不安への対処法

投稿文のみを出力してください。説明や補足は不要です。
"""

    response = model.generate_content(prompt)
    post_text = response.text.strip()

    if len(post_text) > 140:
        post_text = post_text[:137] + "..."

    return post_text


if __name__ == "__main__":
    # テスト実行
    from dotenv import load_dotenv
    load_dotenv()

    test_article = {
        "title": "The Psychology of Trust in Relationships",
        "summary": "Trust is built through consistent actions over time. Research shows that predictability and reliability are key factors in developing secure attachments.",
    }

    post = generate_post(test_article)
    print(f"Generated post ({len(post)} chars):")
    print(post)
