from langchain_google_genai import ChatGoogleGenerativeAI
import os

def normal_chat(query, language):

    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.5
    )

    prompt = f"Answer in {language}:\n{query}"

    response = model.invoke(prompt)

    return response.content