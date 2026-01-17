import os
from dotenv import load_dotenv
base_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(base_dir,"..",".env")
env_path = os.path.abspath(env_path)
load_dotenv(dotenv_path=env_path)

#os.environ["SERPAPI_API_KEY"] = os.getenv('SERPAPI_API_KEY')

from langchain.agents import load_tools,initialize_agent
from langchain_ollama import ChatOllama

llm = ChatOllama(model='mistral',temperature=0)

tools = load_tools(["serpapi","llm-math"],llm=llm)

agent = initialize_agent(tools,llm,agent="zero-shot-react-description",verbose=True)

agent.run("Who is Kareena Kapoor's husband? What is his current age raised to the 0.23 power?")

