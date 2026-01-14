"""Safe starter Streamlit app for LangChain examples.

This file adds defensive imports and a minimal UI so the script
runs even if the installed `langchain` version differs. It
informs the user which components are available and how to fix
missing pieces.
"""

import os
from dotenv import load_dotenv
load_dotenv()

import streamlit as st

# Defensive imports for langchain symbols (different versions expose
# different modules/names). We'll try to import useful classes and
# otherwise set availability flags so the app can run without crashing.
HAS_LANGCHAIN = False
HAS_CHAT_OPENAI = False
HAS_PROMPT_TEMPLATE = False
HAS_PARSER = False
HAS_CHAIN = False

try:
	import langchain
	HAS_LANGCHAIN = True
	try:
		from langchain.chat_models import ChatOpenAI
		HAS_CHAT_OPENAI = True
	except Exception:
		ChatOpenAI = None
	try:
		from langchain.prompts import PromptTemplate
		HAS_PROMPT_TEMPLATE = True
	except Exception:
		PromptTemplate = None
	try:
		from langchain.output_parsers import StructuredOutputParser, ResponseSchema
		HAS_PARSER = True
	except Exception:
		StructuredOutputParser = ResponseSchema = None
	try:
		from langchain.chains import LLMChain
		HAS_CHAIN = True
	except Exception:
		LLMChain = None
except Exception:
	langchain = None

def get_env_hint():
	hint = []
	if not os.getenv('OPENAI_API_KEY'):
		hint.append('set OPENAI_API_KEY in your environment or .env')
	if not HAS_LANGCHAIN:
		hint.append('install langchain: `pip install langchain`')
	return '; '.join(hint) or 'all required env vars appear set'

def main():
	st.title('LangChain Starter (safe mode)')
	st.write('This app runs with defensive fallbacks to avoid ImportError.')

	st.subheader('Environment')
	st.write(get_env_hint())

	st.subheader('LangChain availability')
	st.write({
		'langchain_installed': HAS_LANGCHAIN,
		'ChatOpenAI': HAS_CHAT_OPENAI,
		'PromptTemplate': HAS_PROMPT_TEMPLATE,
		'OutputParser': HAS_PARSER,
		'LLMChain': HAS_CHAIN,
	})

	st.subheader('Quick test (no LLM call)')
	prompt = st.text_input('Enter a test prompt', value='Say hello')
	if st.button('Show prompt'):
		st.info(prompt)

	if st.button('Instructions'):
		st.markdown(
			"""
			- If `ChatOpenAI` is missing, install a newer langchain or use the
			  matching LLM class for your version.
			- To enable full functionality, set `OPENAI_API_KEY` and use a
			  langchain version that exposes `ChatOpenAI` and `LLMChain`.
			"""
		)

if __name__ == '__main__':
	main()

