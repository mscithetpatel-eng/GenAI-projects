# from fastapi import FastAPI
# from pydantic import BaseModel
# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser
# from dotenv import load_dotenv
# import os

# load_dotenv()

# app = FastAPI()

# client = ChatOpenAI(
#     model="gpt-3.5-turbo",
#     api_key = os.getenv("OPENAI_API_KEY")
# )

# class ProjectBody(BaseModel):
#     projectname: str
#     projectDescription: str
#     projectDeadline: str
#     projectPrice: int
    
# class Project(BaseModel):
#     id: int
#     components: list[str]
#     description: str
    
# class ProjectResponse(BaseModel):
#     projectname: str
#     projectDeadline: str
#     projectPrice: int
#     project: Project

    
# parser = PydanticOutputParser(pydantic_object=ProjectResponse)

# @app.post("/projectGenerator")
# async def generate_project_plan(data: ProjectBody):

#         prompt = ChatPromptTemplate.from_messages(
#             [
#                 ("system", "You are a helpful project manager. {format}"),
#                 ("user", "Create a project plan for {projectname} with description {projectDescription}, deadline {projectDeadline}, and budget {projectPrice}."),
#             ]
#         )

#         chain = prompt | client | parser

#         response = chain.invoke({
#             "projectname": data.projectname,
#             "projectDescription": data.projectDescription,
#             "projectDeadline": data.projectDeadline,
#             "projectPrice": data.projectPrice,
#             "format": parser.get_format_instructions()
#         })

#         print("\n=========== PROJECT PLAN ===========\n")
#         print(response)
        
#         return {
#             "projectname": data.projectname,
#             "projectDeadline": data.projectDeadline,
#             "projectPrice": data.projectPrice,
#             "project": response.project
#         }