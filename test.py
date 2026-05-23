import streamlit as st
from groq import Groq

# Groq client
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

# Page settings
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Groq AI Chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old chats
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input
user_input = st.chat_input("Type your message...")

if user_input:

    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # AI response
    with st.chat_message("assistant"):

        placeholder = st.empty()

        full_response = ""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages,
            stream=True
        )

        for chunk in response:

            content = chunk.choices[0].delta.content

            if content:
                full_response += content
                placeholder.markdown(full_response + "▌")

        placeholder.markdown(full_response)

    # Save response
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response
    })
