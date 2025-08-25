from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv
load_dotenv()
import os
deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
api_version=os.getenv("AZURE_OPENAI_API_VERSION")
api_key=os.getenv("OPENAI_API_KEY")
endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")


model = AzureChatOpenAI(
        azure_deployment=deployment, 
        api_version=api_version,
        azure_endpoint=endpoint,
        api_key=api_key,
        temperature=1.5,
        max_tokens=10,
    )


result=model.invoke("write a 5 line poem on cricket")
print(result.content)
