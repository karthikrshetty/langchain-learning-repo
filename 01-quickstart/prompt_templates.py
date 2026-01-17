from langchain.prompts import PromptTemplate

prompt = PromptTemplate (
    input_variables = ["product"],
    template="What is a good name for the company that makes {product}?",
)

print(prompt.format(product="colorful socks"))