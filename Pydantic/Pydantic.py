from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
load_dotenv()


llm = init_chat_model('groq:llama-3.3-70b-versatile')

class Person(BaseModel):
    Name:str
    Age:Optional[str]
    Net_worth : Optional[int]
    

class Output_Format(BaseModel):
    Title:str
    release_year : Optional[int]
    genre:List[str]
    director:Optional[str]
    cast:List[Person]
    rating:Optional[str]
    summary:str

parser  = PydanticOutputParser(pydantic_object= Output_Format)

prompt = ChatPromptTemplate.from_messages([('system',"""
    Extract the movie details in given format
    {format}
"""),('human','{movie}')])

final_prompt = prompt.invoke({'format':parser.get_format_instructions(),'movie':'3 idiots'})
response = llm.invoke(final_prompt)
print(response.content)