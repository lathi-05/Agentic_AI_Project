import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Set Gemini API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyBx6XTEgAZlWVhBIxKc-UDPtSY_9EZAius"

# Load Gemini model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# Read notes file
with open("notes.txt", "r") as file:
    notes = file.read()

# Prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful study assistant.

Use the notes below to answer the question clearly.

Notes:
{notes}

Question:
{question}
""")

# Streamlit UI
st.title("📚 AI Study Assistant")

question = st.text_input("Ask your question")

if st.button("Get Answer"):

    if question.strip() == "":
        st.warning("Please enter a question")

    else:
        chain = prompt | llm

        response = chain.invoke({
            "notes": notes,
            "question": question
        })

        st.subheader("Answer")
        st.success(response.content)