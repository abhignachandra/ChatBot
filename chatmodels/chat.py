import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage



# Model
model = ChatMistralAI(model="mistral-small-2506", temperature=0.3)

# UI
st.title("🤖 Pravarika Chatbot")

SYSTEM_PROMPT = "You are a helpful AI assistant."

# Session
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]

# Display messages
for msg in st.session_state.messages:
    if isinstance(msg, SystemMessage):
        continue

    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.write(msg.content)

# Input
if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.write(prompt)

    try:
        response = model.invoke(st.session_state.messages)

        st.session_state.messages.append(AIMessage(content=response.content))

        with st.chat_message("assistant"):
            st.write(response.content)

    except Exception as e:
        st.error(f"Error: {e}")