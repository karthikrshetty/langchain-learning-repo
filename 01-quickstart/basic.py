from langchain_ollama import ChatOllama

llm = ChatOllama(model='mistral',temperature=0.9)

text = "What would be a good company name for a company that makes colorful socks? just reply 1 company name no explanations needed."

print(llm.invoke(text))