# 🚀 LangChain Learning & GenAI Projects

This repository contains my hands-on learning and implementation of **LangChain**, **LLMs**, and **GenAI application development** using Python.

The goal of this repo is to build a strong foundation in **chat-based systems, prompt engineering, structured outputs, and UI integration**.

---

## 📌 What This Repo Covers

### 1️⃣ Basic Chatbot
- Built a simple chatbot using LangChain
- Integrated LLM using `init_chat_model`
- Handles basic user queries

---

### 2️⃣ Chatbot with History
- Implemented conversational memory using:
  - `SystemMessage`
  - `HumanMessage`
  - `AIMessage`
- Enables multi-turn conversations
- Maintains context across interactions

---

### 3️⃣ ChatPromptTemplate
- Learned how to structure prompts using:
  - `system` role
  - `human` role
- Built dynamic prompts with placeholders
- Improved response quality with better prompt design

---

### 4️⃣ Pydantic for Structured Output
- Created schemas using **Pydantic**
- Used `PydanticOutputParser` to:
  - Extract structured data from LLM responses
  - Convert unstructured text into JSON format
- Built reliable pipelines: