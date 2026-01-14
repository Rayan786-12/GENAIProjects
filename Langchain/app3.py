from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize LLM (RunPod OpenAI-compatible)
llm = ChatOpenAI(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    base_url="https://api.runpod.ai/v2/{/openai",
    temperature=0.3,
    max_tokens=256,
)

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that translates {input_language} to {output_language}."),
    ("human", "{text}")
])

# LangChain Expression Language (LCEL)
chain = prompt | llm | StrOutputParser()

# Streamlit UI
st.set_page_config(page_title="RunPod Translator", page_icon="🌍")
st.title("🌍 LangChain + RunPod Translator")

input_text = st.text_area("Enter text to translate", "Hello, how are you?")
input_language = st.text_input("Input language", "English")
output_language = st.text_input("Output language", "Spanish")

if st.button("Translate"):
    with st.spinner("Translating..."):
        result = chain.invoke({
            "text": input_text,
            "input_language": input_language,
            "output_language": output_language,
        })
        st.success(result)
