from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import requests

# Get API Key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Function to call OpenRouter
def my_output(query) -> str:
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek/deepseek-chat",  # You can change model here
        "messages": [
            {"role": "user", "content": query}
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    result = response.json()
    return result["choices"][0]["message"]["content"]


# Streamlit UI
st.set_page_config(page_title="QUERY_BOT")
st.header("QUERY_BOT")

user_input = st.text_input("Input", key="input")
submit = st.button("Ask your query")

if submit and user_input:
    response = my_output(user_input)
    st.subheader("The Response is:")
    st.write(response)