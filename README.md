# おばちゃっとボット

大阪のおばちゃんキャラクターと会話できるチャットボットです。

## 特徴

- 大阪弁でフレンドリーに返答してくれます
- 会話履歴を保持し、文脈を理解した返答が可能です
- Google Gemini 2.5 Flash を使用しています

## セットアップ

### 必要なもの

- Python 3.13+
- [uv](https://github.com/astral-sh/uv)
- Gemini API キー（[Google AI Studio](https://aistudio.google.com/app/apikey) で無料取得）

### インストール

```bash
uv sync
```

### 設定

`.env` ファイルをプロジェクトルートに作成し、APIキーを設定してください：

```
GEMINI_API_KEY=your_api_key_here
```

### 起動

```bash
uv run streamlit run app.py
```

ブラウザで http://localhost:8501 にアクセスしてください。

## 公開URL

以下のURLからどなたでもアクセスできます：

https://b4kadaichatbot-mauypa7we6zvhee9ayodv3.streamlit.app/
