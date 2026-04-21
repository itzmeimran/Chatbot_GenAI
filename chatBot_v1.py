from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()
def chatBot_v1():
    llm = init_chat_model('groq:llama-3.3-70b-versatile')
    history = []
    while True:
        query = input('> ')
        if query.lower() in ['0','exit','bye']:
            break
        history.append(f"user: {query}")
        full_prompt = "\n".join(history) + "\nAssistant:"
        response = llm.invoke(full_prompt)
        history.append(f"Assistant: {response.content}")
        print(response.content)


if __name__ == "__main__":
    chatBot_v1()
