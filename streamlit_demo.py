import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.globals import set_debug

set_debug(True)

st.title("Ask Anything")
with st.sidebar:
    st.title("Enter your API Key")
    OPENAI_API_KEY = st.text_input("Enter your OpenAI API Key",type="password")
    st.button("Submit your Key")
if not OPENAI_API_KEY:
    st.info("Please enter your OpenAI API Key to continue.")
    st.stop()
llm = ChatOpenAI(model="gpt-4o-mini",api_key=OPENAI_API_KEY)
question = st.text_input("Enter the question?")
if st.button("Submit"):
    if question:
        response = llm.invoke(question)
        st.write(response.content)

