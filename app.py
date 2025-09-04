
from langchain_openai import ChatOpenAI 
from langchain_core.prompts import ChatPromptTemplate  
#  use for handle prompts 
from langchain_core.output_parser import StrOutputParser 
# use for handle the response of langchain 

import streamlit 
import os 
from dotenv import load_dotenv 

load_dotenv()

os.environ["OPEN_API_KEY"]=os.getenv("OPEN_API_KEY") 
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY") 
os.environ["LANGCHAIN_TRACKING_V2"]=True 

## creating chatbot 

# prompt system 
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful assistant. please provide response to user queries"),
        ("user","Question:{question}")
    ]
)

# streamlit 
st.title("Langchain Demo With OpenAI ")
input_text = st.text_input("Search the topic you want")

# openai llm call 
llm=ChatOpenAI(model="gpt-3.5-turbo")
output_parser = StrOutputParser()

# chain 
chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))
