# X Auto Post System - 先輩くん

心理学・認知行動療法の知見を「先輩くん」キャラクターで発信する自動投稿システム

## 仕組み

```
[心理学系RSSフィード] → [Gemini API] → [X API] → 自動投稿
                         (変換)
```

1日5回（7:00, 11:00, 15:00, 19:00, 22:00 JST）自動投稿

## セットアップ手順

### 1. GitHubリポジトリを作成

1. GitHub (https://github.com) にログイン
2. 「New repository」をクリック
3. リポジトリ名: `x-auto-post`（任意）
4. **Private** を選択（APIキーを守るため）
5. 「Create repository」をクリック

### 2. コードをアップロード

このフォルダ内のファイルをすべてアップロード。

**方法A: GitHub Desktop を使う場合**
1. GitHub Desktop をインストール
2. 作成したリポジトリをクローン
3. このフォルダの中身をコピー
4. Commit & Push

**方法B: コマンドラインの場合**
```bash
cd X-auto-post
git init
git remote add origin https://github.com/YOUR_USERNAME/x-auto-post.git
git add .
git commit -m "Initial commit"
git push -u origin main
```

### 3. GitHub Secrets を設定

GitHub リポジトリページで:

1. 「Settings」→「Secrets and variables」→「Actions」
2. 「New repository secret」で以下を追加:

| Name | Value |
|------|-------|
| `X_API_KEY` | X APIキー |
| `X_API_SECRET` | X APIシークレット |
| `X_ACCESS_TOKEN` | Xアクセストークン |
| `X_ACCESS_TOKEN_SECRET` | Xアクセストークンシークレット |
| `GEMINI_API_KEY` | Gemini APIキー |

### 4. GitHub Actions を有効化

1. 「Actions」タブをクリック
2. 「I understand my workflows, go ahead and enable them」をクリック

### 5. テスト実行

1. 「Actions」タブ
2. 左側の「Auto Post to X」を選択
3. 「Run workflow」→「Run workflow」をクリック
4. 緑色のチェックが出れば成功

## ローカルでテスト実行

```bash
# 1. 仮想環境を作成
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# 2. パッケージをインストール
pip install -r requirements.txt

# 3. 環境変数を設定
copy .env.example .env
# .env ファイルを編集してAPIキーを入力

# 4. 実行
python src/main.py
```

## ファイル構成

```
X-auto-post/
├── .github/workflows/
│   └── post.yml           # 定期実行設定
├── src/
│   ├── main.py            # メイン処理
│   ├── rss_fetcher.py     # RSS取得
│   ├── content_generator.py  # AI生成
│   └── x_poster.py        # X投稿
├── config/
│   ├── rss_sources.yaml   # 情報源リスト
│   └── posting_rules.md   # 表記ルール
├── requirements.txt
└── README.md
```

## カスタマイズ

### 投稿時間を変更

`.github/workflows/post.yml` の cron 設定を編集:

```yaml
schedule:
  - cron: '0 22 * * *'   # 7:00 JST = 22:00 UTC (前日)
```

### RSSソースを追加

`config/rss_sources.yaml` に追加:

```yaml
- name: "ソース名"
  url: "https://example.com/feed"
  category: "psychology"
```

### キャラクター設定を変更

`config/posting_rules.md` を編集
