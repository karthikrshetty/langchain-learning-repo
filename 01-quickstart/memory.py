from langchain_ollama import ChatOllama
from langchain import ConversationChain
from langchain.prompts import PromptTemplate

llm = ChatOllama(model='mistral',temperature=0)

custom_prompt = PromptTemplate( input_variables=["history", "input"], template="You are a concise assistant. Only answer what is asked.\n\n{history}\nHuman: {input}\nAI:" )

conversation = ConversationChain(llm=llm,prompt=custom_prompt,verbose=True)

print(conversation.predict(input="Hi There"))

print(conversation.predict(input="I'm doing well! Just having a conversation with an AI."))