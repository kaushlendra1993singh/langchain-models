from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv
import streamlit as st
import os
load_dotenv()

deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
api_version=os.getenv("AZURE_OPENAI_API_VERSION")
api_key=os.getenv("OPENAI_API_KEY")
endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
model = AzureChatOpenAI(
        azure_deployment=deployment, 
        api_version=api_version,
        azure_endpoint=endpoint,
        api_key=api_key,
        temperature=1.5
    )
st.header('Research tool')
user_input = st.text_input('enter your prompt')
if st.button('summarize'):
    result= model.invoke(user_input)
    st.write(result.content)    