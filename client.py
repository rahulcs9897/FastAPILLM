import requests
import streamlit as st

def get_openai_response(input_text):
    response=requests.post("http://localhost:8000/essay/invoke",
    json={'input':{'topic':input_text}})

        # DEBUG
    print("Status code:", response.status_code)
    print("Raw response:", response.text)

    if response.status_code != 200:
        return f"Error from API: {response.text}"

    try:
        data = response.json()
    except Exception as e:
        return f"Invalid JSON response: {response.text}"

    return data["output"]["content"]

def get_groq_response(input_text):
    response=requests.post(
    "http://localhost:8000/poem/invoke",
    json={'input':{'topic':input_text}})

        # DEBUG
    print("Status code:", response.status_code)
    print("Raw response:", response.text)

    if response.status_code != 200:
        return f"Error from API: {response.text}"

    try:
        data = response.json()
    except Exception as e:
        return f"Invalid JSON response: {response.text}"

    return data["output"]["content"]

    ## streamlit framework

st.title('Langchain Demo With Open AI and Groq API')
input_text1=st.text_input("Write an essay on")
input_text2=st.text_input("Write a poem on")

if input_text1:
    st.write(get_openai_response(input_text1))

if input_text2:
    st.write(get_groq_response(input_text2))