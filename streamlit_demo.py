import os
from dotenv import load_dotenv
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.globals import set_debug

set_debug(True)
load_dotenv()
st.title("Ask Anything")
with st.sidebar:
    st.title("Enter your API Key")
    OPENAI_API_KEY = st.text_input("Enter your OpenAI API Key",type="password")
if not OPENAI_API_KEY:
    st.info("Please enter your OpenAI API Key to continue.")
    st.stop()
llm = ChatOpenAI(model="gpt-4o-mini",api_key=OPENAI_API_KEY)
question = st.text_input("Enter the question?")
if question:
    response = llm.invoke(question)
    st.write(response.content)

