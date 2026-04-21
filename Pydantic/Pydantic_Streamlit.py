import streamlit as st
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from pydantic import BaseModel
from typing import List, Optional

load_dotenv()

st.set_page_config(page_title="Movie Extractor", page_icon="🎬")

# ---------------- LLM ----------------
llm = init_chat_model("groq:llama-3.3-70b-versatile")

# ---------------- Schema ----------------
class Person(BaseModel):
    Name: str
    Age: Optional[str]
    Net_worth: Optional[int]


class Output_Format(BaseModel):
    Title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[str]
    summary: str


parser = PydanticOutputParser(pydantic_object=Output_Format)

# ---------------- Prompt ----------------
prompt = ChatPromptTemplate.from_messages([
    ("system", """
Extract the movie details in the given format.

{format_instructions}

STRICTLY return valid JSON only.
"""),
    ("human", "{movie}")
])

chain = prompt | llm

# ---------------- UI ----------------
st.title("🎬 Movie Details Extractor")
st.caption("Extract structured movie data using AI")

movie_name = st.text_input("Enter movie name", placeholder="e.g. Interstellar")

if st.button("Extract Details"):

    if movie_name.strip() == "":
        st.warning("Please enter a movie name")
    else:
        with st.spinner("Extracting details..."):

            try:
                response = chain.invoke({
                    "format_instructions": parser.get_format_instructions(),
                    "movie": movie_name
                })

                # Raw Output
                st.subheader("🧠 Raw LLM Output")
                st.code(response.content, language="json")

                # Parsed Output
                parsed = parser.parse(response.content)

                st.subheader("✅ Structured Output")
                st.json(parsed.model_dump())

                # Pretty Display
                st.subheader("🎯 Clean View")
                st.write(f"**Title:** {parsed.Title}")
                st.write(f"**Year:** {parsed.release_year}")
                st.write(f"**Director:** {parsed.director}")
                st.write(f"**Genre:** {', '.join(parsed.genre)}")
                st.write(f"**Rating:** {parsed.rating}")
                st.write(f"**Summary:** {parsed.summary}")

                st.subheader("🎭 Cast")
                for person in parsed.cast:
                    st.write(f"- {person.Name} | Age: {person.Age} | Net Worth: {person.Net_worth}")

            except Exception as e:
                st.error(f"Error parsing output: {e}")