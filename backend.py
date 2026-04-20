from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

def initiate_llm():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",  # Very capable model
        api_key=api_key,
        temperature=0.7,  # Adjust for creativity
    )
    return llm

def get_restaurant_name(cuisine: str) -> str:

    llm = initiate_llm()

    restaurant_name_prompt = PromptTemplate.from_template(
        "Give me a suitable name for a {cuisine} restaurant. Suggest only one name and don't give further text information."
    )

    chain1 = restaurant_name_prompt | llm | StrOutputParser()

    restaurant_name = chain1.invoke({'cuisine': cuisine})
    return restaurant_name

def get_menu_items(restaurant_name: str, cuisine: str) -> str:

    llm = initiate_llm()

    menu_items_prompt = PromptTemplate.from_template(
        "Give me a list (ordered list) of 5 popular dishes for {restaurant_name}, which is a {cuisine} restaurant. Suggest only the dish names and don't give further text information."
    )

    chain2 = menu_items_prompt | llm | StrOutputParser()

    menu_items = chain2.invoke({
        'restaurant_name': restaurant_name,
         'cuisine': cuisine
    })
    return menu_items