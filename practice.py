# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser
# from dotenv import load_dotenv
# from pydantic import BaseModel

# load_dotenv()

# llm = ChatOpenAI(
#     model="gpt-3.5-turbo"
# )

# class question(BaseModel):
#     text: str
#     options: list[str]
#     correct_answer: str

# class questionpaper(BaseModel):
#     topic: str
#     passing_marks: int
#     question: list[question]
    

# prompt = ChatPromptTemplate.from_messages(
#     [
#         ("system", "You are a Question Paper Generator {format}."),
#         ("user", "Create a question paper on {topic} of marks {marks} and question type {questiontype} with {marksperquestion} marks per question.")
#     ]
# )

# parser = PydanticOutputParser(pydantic_object=questionpaper)

# chain = prompt | llm | parser

# response = chain.invoke({
#     "topic": "Mathematics",
#     "marks": 100,
#     "questiontype": "Multiple Choice Questions",
#     "marksperquestion": 5,
#     "format": parser.get_format_instructions()
# })

# print(response)







