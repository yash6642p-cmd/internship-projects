import streamlit as st
import google.generativeai as genai


API_KEY = "enter your api key"   

if not API_KEY:
    st.error("Gemini API key missing!")
    st.stop()

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


st.set_page_config(page_title="Jarvis AI ", page_icon="🤖")
st.title("🤖 Jarvis ")
st.write("Your personal AI assistant built using Streamlit + Gemini Flash.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello, I am Jarvis. How can I help you?"}
    ]


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_input = st.chat_input("Ask Jarvis anything...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    gemini_history = []

    for m in st.session_state.messages:
        
        role = "user" if m["role"] == "user" else "model"

        gemini_history.append({
            "role": role,
            "parts": [{"text": m["content"]}]
        })

    with st.chat_message("assistant"):
        with st.spinner("Jarvis is thinking..."):
            response = model.generate_content(gemini_history)
            reply = response.text
            st.write(reply)
