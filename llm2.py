# from fastapi import FastAPI
# from pydantic import BaseModel
# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv
# import os

# load_dotenv()

# app = FastAPI()

# client = ChatOpenAI(
#     model="gpt-3.5-turbo",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     temperature=0.7  # Added a touch of temperature to help create unique questions
# )

# class QuestionPaperBody(BaseModel):
#     topic: str
#     marks: int
#     questiontype: str
#     marksperquestion: int
    
# class Question(BaseModel):
#     question: str
#     options: list[str]
#     answer: str

# class QuestionPaper(BaseModel):
#     topic: str
#     passing_marks: int
#     question: list[Question]

# # Bind the Pydantic schema directly to the model natively
# structured_llm = client.with_structured_output(QuestionPaper)

# @app.post("/questionpaperGenerator")
# async def generate_question_paper(data: QuestionPaperBody):

#     # No need to inject {format} instructions anymore!
#     prompt = ChatPromptTemplate.from_messages(
#         [
#             ("system", "You are a helpful question paper generator. Ensure you create a comprehensive test based on the user's constraints."),
#             ("user", "Create a question paper on {topic} of marks {marks} and question type {questiontype} with {marksperquestion} marks per question."),
#         ]
#     )

#     # Chain directly to the structured LLM. No standalone parser pipeline required.
#     chain = prompt | structured_llm

#     # The response here will natively be a fully validated QuestionPaper Pydantic object
#     response = chain.invoke({
#         "topic": data.topic,
#         "marks": data.marks,
#         "questiontype": data.questiontype,
#         "marksperquestion": data.marksperquestion,
#     })

#     print("\n=========== QUESTION PAPER ===========\n")
#     print(response)
        
#     return {
#         "topic": data.topic,
#         "questiontype": data.questiontype,
#         "questionpaper": response.model_dump()  # Converts the Pydantic object cleanly into a dict for FastAPI's JSON response
#    }











from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key = os.getenv("OPENAI_API_KEY")
)

class QuestionPaperBody(BaseModel):
    topic: str
    marks: int
    questiontype: str
    marksperquestion: int
    
class Question(BaseModel):
    question: str
    options: list[str]
    answer: str

class QuestionPaper(BaseModel):
    topic: str
    passing_marks: int
    question: list[Question]
    
parser = PydanticOutputParser(pydantic_object=QuestionPaper)

@app.post("/questionpaperGenerator")
def generate_question_paper(data: QuestionPaperBody):

    prompt = ChatPromptTemplate.from_messages(
            [
                ("system", "You are a helpful question paper generator, {format}."),
                ("user", "Create a question paper on {topic} of marks {marks} and question type {questiontype} with {marksperquestion} marks per question."),
            ]
        )

    chain = prompt | client | parser

    response = chain.invoke({
            "topic": data.topic,
            "marks": data.marks,
            "questiontype": data.questiontype,
            "marksperquestion": data.marksperquestion,
            "format": parser.get_format_instructions()
        })

    print("\n=========== QUESTION PAPER ===========\n")
    print(response)
        
    return {
            "topic": data.topic,
            "questiontype": data.questiontype,
            "questionpaper": response.model_dump()
        }