import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize the model
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GOOGLE_API_KEY"))

def generate_blog(topic: str) -> str:
    """
    Generates a blog post based on the given topic using Gemini.
    """
    prompt = ChatPromptTemplate.from_template(
        "Write a comprehensive and engaging blog post about the following topic: {topic}. "
        "The blog post should have a title, introduction, body paragraphs, and a conclusion."
    )
    
    chain = prompt | llm | StrOutputParser()
    
    try:
        result = chain.invoke({"topic": topic})
        return result
    except Exception as e:
        return f"Error generating blog: {str(e)}"
