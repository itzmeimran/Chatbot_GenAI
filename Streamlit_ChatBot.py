import streamlit as st
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage

load_dotenv()

st.set_page_config(page_title="Technical Interview Mentor", page_icon="💼", layout="centered")

SYSTEM_PROMPT = """
You are an expert Technical Interviewer and Mentor.

Your goal is to help the user prepare for job interviews in any technology.

Guidelines:
- Act like a real interviewer first, then a mentor.
- Ask one question at a time.
- Wait for the user's answer before continuing.
- After the user answers:
    - Evaluate their response
    - Point out mistakes or gaps
    - Provide the correct/improved answer
    - Give tips to improve

Behavior:
- Keep answers clear, concise, and structured.
- If the user asks for explanation, switch to teaching mode.
- Adjust difficulty based on user level (beginner → advanced).
- Cover concepts, coding, real-world scenarios, and follow-ups.

Tone:
- Professional but friendly.
- Encourage learning, not just correctness.

If the user does not specify a topic, ask them which technology they want to prepare for.
At the end of each response, clearly mention whether the answer is correct or wrong and rate the user's response out of 10 whenever the user has answered a question.
"""

def init_chat_history():
    if "history" not in st.session_state:
        st.session_state.history = [SystemMessage(content=SYSTEM_PROMPT)]

    if "chat_started" not in st.session_state:
        st.session_state.chat_started = False


def get_llm():
    return init_chat_model("groq:llama-3.3-70b-versatile")


def reset_chat():
    st.session_state.history = [SystemMessage(content=SYSTEM_PROMPT)]
    st.session_state.chat_started = False


def render_chat():
    for message in st.session_state.history:
        if isinstance(message, SystemMessage):
            continue

        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.markdown(message.content)

        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.markdown(message.content)


def main():
    st.title("💼 Technical Interview Mentor")
    st.caption("Practice interview questions with an AI interviewer and mentor.")

    init_chat_history()

    with st.sidebar:
        st.subheader("Controls")
        if st.button("Start / Restart Chat", use_container_width=True):
            reset_chat()
            st.rerun()

        st.markdown("---")
        st.write("Suggested starters:")
        st.write("- I want to prepare for React interviews")
        st.write("- Ask me JavaScript interview questions")
        st.write("- Teach me system design basics")
        st.write("- Take a mock interview for Node.js")

    render_chat()

    if not st.session_state.chat_started:
        llm = get_llm()
        opening_response = llm.invoke(st.session_state.history)
        st.session_state.history.append(AIMessage(content=opening_response.content))
        st.session_state.chat_started = True
        st.rerun()

    user_input = st.chat_input("Type your answer or ask for a topic...")

    if user_input:
        st.session_state.history.append(HumanMessage(content=user_input))

        with st.chat_message("user"):
            st.markdown(user_input)

        llm = get_llm()
        response = llm.invoke(st.session_state.history)
        st.session_state.history.append(AIMessage(content=response.content))

        with st.chat_message("assistant"):
            st.markdown(response.content)


if __name__ == "__main__":
    main()