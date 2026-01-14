# app.py
from dotenv import load_dotenv
import os
import streamlit as st

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env
load_dotenv()

# Get RunPod credentials from environment
RUNPOD_API_KEY = os.getenv("RUNPOD_API_KEY")
RUNPOD_ENDPOINT_ID = os.getenv("RUNPOD_ENDPOINT_ID")

# Build the OpenAI-compatible base URL for your RunPod endpoint
# Format: https://api.runpod.ai/v2/ENDPOINT_ID/openai/v1
base_url = f"https://api.runpod.ai/v2/{RUNPOD_ENDPOINT_ID}/openai/v1"

# Initialize LLM (RunPod OpenAI-compatible)
# MODEL_NAME must match the model name served by your endpoint,
# e.g. a Hugging Face repo like "meta-llama/Meta-Llama-3-8B-Instruct". [[vLLM OpenAI guide](https://docs.runpod.io/serverless/vllm/openai-compatibility#model-naming)]
llm = ChatOpenAI(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    api_key=RUNPOD_API_KEY,
    base_url=base_url,
    temperature=0.3,
    max_tokens=256,
)

# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant that translates {input_language} to {output_language}.",
        ),
        ("human", "{text}"),
    ]
)

# LangChain Expression Language (LCEL) chain
chain = prompt | llm | StrOutputParser()

# Streamlit UI
st.set_page_config(page_title="RunPod Translator", page_icon="🌍")
st.title("🌍 LangChain + RunPod Translator")

input_text = st.text_area("Enter text to translate", "Hello, how are you?")
input_language = st.text_input("Input language", "English")
output_language = st.text_input("Output language", "Spanish")

if st.button("Translate"):
    with st.spinner("Translating..."):
        result = chain.invoke(
            {
                "text": input_text,
                "input_language": input_language,
                "output_language": output_language,
            }
        )
        st.success(result)