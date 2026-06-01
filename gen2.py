# from openai import OpenAI

# api_key = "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"


# client = OpenAI(
#     api_key=api_key
# )

# message = [
#     {
#         "role": "system",
#         "content": "You are a helpful assistant."
#     }
# ]

# for i in range(3):
#     user_input = input("User: ")
#     message.append({
#         "role": "user",
#         "content": user_input
#     })
    
#     response = client.chat.completions.create(
#         model="gpt-3.5-turbo",
#         messages=message
#     )

#     assistant_response = response.choices[0].message.content
#     print("Assistant:", assistant_response)

#     message.append({
#         "role": "assistant",
#         "content": assistant_response
#     })












from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
    )

arr = [
    ("system", "You are a helpful assistant.")
]

for i in range(5):
    
    x = input("Enter your query: ")
    arr.append(("user", x))
    prompt = ChatPromptTemplate.from_messages(
        arr
    )
    
    chain = prompt | client 
    response = chain.invoke({})
    arr.append(("ai", response.content))
    print(response.content)