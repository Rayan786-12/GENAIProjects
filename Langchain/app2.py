from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
import dotenv
print("hello world")
os.environ['OPENAI_API_KEY']='rpa_JUVYGFATS2KMTWZGMS2N43418KBZATQ20XSULUHL1a8tvy'

llm = ChatOpenAI(
    model="meta-llama/Meta-Llama-3-8B-Instruct",  # example
    base_url="https://api.runpod.ai/v2/YOUR_ENDPOINT_ID/openai",
    temperature=0.3,
)

prompt = ChatPromptTemplate.from_template(
    [
        ('system', 'You are a helpful assistant that translates {input_language} to {output_language}.'),
        ('user', '{text}'),
    ]
)

chain = prompt | llm | StrOutputParser()

st.title('LangChain Demo with OPENAI API')
input_text=st.text_input('Enter text to translate', value='Hello, how are you?')
input_language=st.text_input('Input language', value='English')
chain.invoke({
    'text': input_text})
