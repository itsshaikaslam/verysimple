import os
import google.generativeai as genai

# Configure the API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_blog(topic: str) -> str:
    """
    Generates a blog post based on the given topic using Gemini.
    """
    try:
        # Use the gemini-2.5-flash model (stable version available with API key)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = (
            f"Write a comprehensive and engaging blog post about the following topic: {topic}. "
            "The blog post should have a title, introduction, body paragraphs, and a conclusion."
        )
        
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        return f"Error generating blog: {str(e)}"
