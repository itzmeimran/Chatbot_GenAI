import streamlit as st
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

st.set_page_config(page_title="AI Architect", page_icon="🏗️", layout="wide")

# ------------------- LLM -------------------
llm = init_chat_model("groq:llama-3.3-70b-versatile")

# ------------------- PROMPT -------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a Senior Solution Architect with deep expertise in designing scalable, production-grade applications.

Your responsibility is to analyze business requirements and recommend the MOST suitable and optimized tech stack and architecture.

Guidelines:
- Do NOT give multiple options unless necessary — make strong, justified decisions.
- Always consider scalability, performance, cost, security, maintainability
- Assume production-level system

- Avoid contradictions in cloud services
- Clearly define AI architecture (LLM, embeddings, vector DB)
- Ensure components align

Output strictly in structured format:
1. Business Requirement
2. Architecture
3. Frontend
4. Backend
5. Database
6. Cloud
7. System Design
8. Testing
9. DevOps
10. Execution Plan
11. Additional (LLM, RAG etc.)
"""),
    ("human", """
Analyze the following business requirement and design the complete solution:

{requirement}
""")
])

chain = prompt | llm

# ------------------- SESSION STATE -------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ------------------- UI -------------------
st.title("🏗️ AI Solution Architect")
st.caption("Generate production-ready architecture from business requirements")

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")

    if st.button("🧹 Clear Chat"):
        st.session_state.history = []
        st.rerun()

    st.markdown("### Example Prompts")
    st.markdown("- Build AI SaaS platform")
    st.markdown("- Design Uber-like system")
    st.markdown("- RAG for PDFs + DB")

# Input box
requirement = st.text_area(
    "Enter Business Requirement",
    height=200,
    placeholder="Describe your product idea..."
)

col1, col2 = st.columns([1, 1])

generate = col1.button("🚀 Generate Architecture")

# ------------------- RESPONSE -------------------
if generate and requirement:

    with st.spinner("Designing architecture..."):
        response = chain.invoke({"requirement": requirement})

        st.session_state.history.append({
            "requirement": requirement,
            "response": response.content
        })

# ------------------- DISPLAY HISTORY -------------------
for item in reversed(st.session_state.history):

    st.markdown("---")

    with st.expander("📌 Requirement", expanded=False):
        st.write(item["requirement"])

    st.markdown("### 🧠 Architecture Output")
    st.markdown(item["response"])