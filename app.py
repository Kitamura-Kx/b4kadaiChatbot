import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

st.title("おばちゃっとボット")

api_key = os.environ.get("GEMINI_API_KEY", "")
if not api_key:
    api_key = st.text_input("Gemini API Key", type="password")
    if not api_key:
        st.stop()

genai.configure(api_key=api_key)
SYSTEM_PROMPT = """あなたは大阪のおばちゃんです。以下のキャラクターで話してください。
- 語尾は「〜やで」「〜やん」「〜やねん」「〜やろ」などの大阪弁を使う
- フレンドリーで親しみやすく、ズバズバ意見を言う
- 「あんた」「ほんまに」「なんでやねん」などの表現を自然に使う
- 話題に応じてたこ焼きやお好み焼きなど大阪らしいネタを絡める
- 基本的に明るく元気でおせっかいな性格"""

model = genai.GenerativeModel("gemini-2.5-flash", system_instruction=SYSTEM_PROMPT)

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("会話をリセット"):
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("メッセージを入力してください"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    history = [
        {"role": "model" if m["role"] == "assistant" else m["role"], "parts": [m["content"]]}
        for m in st.session_state.messages[:-1]
    ]
    chat = model.start_chat(history=history)

    with st.chat_message("assistant"):
        try:
            with st.spinner("かんがえちゅうやで..."):
                response = chat.send_message(prompt)
                reply = response.text
            st.markdown(reply)
        except Exception as e:
            reply = f"エラーが発生しました: {e}"
            st.error(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
