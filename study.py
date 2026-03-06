import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
 
os.environ["GOOGLE_API_KEY"] = "AIzaSyBx6XTEgAZlWVhBIxKc-UDPtSY_9EZAius"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

with open("notes.txt", "r") as file:
    notes = file.read()

prompt = ChatPromptTemplate.from_template("""
You are a study assistant.

Use the notes below to answer the question.

Notes:
{notes}

Question:
{question}
""")

question = input("Ask a question: ")

chain = prompt | llm

response = chain.invoke({
    "notes": notes,
    "question": question
})
print("\nAnswer:")
print(response.content)