import streamlit as st
import requests

st.title("🍔 Restaurant Agent")
st.write("Assalam o Alaikum! Main aap ka restaurant agent hoon. Menu ya order ke liye message likhen.")

WEBHOOK_URL = "https://bismamursheed.app.n8n.cloud/webhook/0944e67d-d166-4dd4-8eb5-e3c1026a4914/chat"

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Apna message likhen...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    try:
        response = requests.post(WEBHOOK_URL, json={"message": user_input}, timeout=60)
        reply = response.text
    except Exception as e:
        reply = "Abhi agent se rabta nahi ho raha. Thodi der baad try karen."

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
