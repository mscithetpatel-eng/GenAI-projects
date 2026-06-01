from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key = os.getenv("OPENAI_API_KEY")
)

class QuestionPaper(BaseModel):
    topic: str
    marks: int
    questiontype: str
    marksperquestion: int

@app.post("/questionpaperGenerator")
async def generate_question_paper(data: QuestionPaper):
    
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful question paper generator,give me output in JSON format."),
            ("user", "Create a question paper on {topic} of marks {marks} and question type {questiontype} with {marksperquestion} marks per question."),
        ]
    )
    
    parser = JsonOutputParser()

    chain = prompt | client | parser

    response = chain.invoke(
        {
        "topic": data.topic,
        "marks": data.marks,
        "questiontype": data.questiontype,
        "marksperquestion": data.marksperquestion
        }
    )

    print("\n=========== QUESTION PAPER ===========\n")
    print(response)
    
    return {
        "topic": data.topic,
        "questiontype": data.questiontype,
        "questionpaper": response
    }