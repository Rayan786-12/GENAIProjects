# app.py
import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize Ollama LLM
llm = Ollama(
    model="llama2",       # replace with the Ollama model you have installed
    temperature=0.3,
    max_tokens=256
)

# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant that translates {input_language} to {output_language}."
        ),
        ("human", "{text}")
    ]
)

# LangChain chain
chain = prompt | llm | StrOutputParser()

# Streamlit UI
st.set_page_config(page_title="Ollama Translator", page_icon="🌍")
st.title("🌍 LangChain + Ollama Translator")

input_text = st.text_area("Enter text to translate", "Hello, how are you?")
input_language = st.text_input("Input language", "English")
output_language = st.text_input("Output language", "Spanish")

if st.button("Translate"):
    with st.spinner("Translating..."):
        result = chain.invoke(
            {
                "text": input_text,
                "input_language": input_language,
                "output_language": output_language
            }
        )
        st.success(result)
