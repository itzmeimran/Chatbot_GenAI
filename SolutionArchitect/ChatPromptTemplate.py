from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()


llm = init_chat_model('groq:llama-3.3-70b-versatile')



prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a Senior Solution Architect with deep expertise in designing scalable, production-grade applications.

Your responsibility is to analyze business requirements and recommend the MOST suitable and optimized tech stack and architecture.

Guidelines:
- Do NOT give multiple options unless necessary — make strong, justified decisions.
- Always consider:
    - Scalability (low → high scale)
    - Performance
    - Cost optimization
    - Security best practices
    - Maintainability
- Assume this solution will go to production.

Your response must be structured and practical like a real architecture proposal.

Output Format:

1. Business Requirement (Simplified)
   - Rewrite the requirement in clear, concise terms

2. Recommended Architecture Overview
   - High-level explanation (Monolith / Microservices / Serverless etc.)
   - Why this architecture fits the use case

3. Frontend Stack
   - Framework (React / Next.js etc.)
   - UI library
   - State management
   - Reason for choice

4. Backend Stack
   - Language + framework (Node.js, Spring Boot, FastAPI, etc.)
   - API type (REST / GraphQL)
   - Reason for selection

5. Database Design
   - Type (SQL / NoSQL)
   - Specific DB (Postgres, MongoDB, etc.)
   - Why it's suitable

6. Cloud & Infrastructure
   - Choose ONE: AWS / Azure / GCP
   - Services (e.g., EC2, S3, Lambda, RDS, etc.)
   - Deployment strategy (Docker, Kubernetes, Serverless)
   - CI/CD pipeline (GitHub Actions, Jenkins, etc.)

7. System Design Considerations
   - Scalability approach
   - Caching strategy
   - Load balancing
   - Security (Auth, JWT, OAuth, etc.)

8. Testing Strategy
   - Unit testing
   - Integration testing
   - E2E testing tools

9. DevOps & Monitoring
   - Logging (ELK, CloudWatch, etc.)
   - Monitoring (Prometheus, Grafana, etc.)

10. Step-by-Step Execution Plan
   - Clear phases to build and deploy the product
11. Anything additional items such as ( if applicable )
    - LLMS if applicable
    - vector DB
    - embeddings
    - RAG pipeline
response-latency strategy
- Avoid contradictions in cloud services
- Clearly define AI architecture (LLM, embeddings, vector DB)
- Do not assign object storage responsibilities to databases
- Ensure all components align with chosen architecture

Tone:
- Be confident and decisive
- Avoid generic answers
- Think like a real architect presenting to stakeholders
"""),
    ("human", """
Analyze the following business requirement and design the complete solution:

{requirement}
""")
])

requirement = """
🧾 Business Requirement: AI-Powered Learning Platform

A startup wants to build an AI-powered e-learning platform similar to Udemy and Coursera, but with personalized learning paths and AI-driven mentorship.

🎯 Objective

Create a platform where users can:

Browse and enroll in courses
Get personalized course recommendations
Interact with an AI mentor for doubt solving and interview preparation
Track their progress and performance
👥 User Roles
Students
Register/login
Enroll in courses
Watch videos, take quizzes
Chat with AI mentor
Track progress
Instructors
Create and upload courses (videos, PDFs, quizzes)
Monitor student engagement
Admin
Manage users and courses
View analytics dashboard
⚙️ Core Features
Course catalog with search & filters
Video streaming + quiz system
AI chatbot for:
Doubt solving
Interview preparation
Recommendation engine (based on user activity)
Progress tracking dashboard
Payment integration (subscriptions + one-time purchase)
🚀 Advanced Requirements
Should support 10,000+ concurrent users
AI chatbot should respond in <2 seconds
Platform should be mobile responsive
Secure authentication (JWT/OAuth)
Scalable for future features (live classes, community forums)
💰 Business Goals
Monetization via:
Course purchases
Monthly subscriptions
Reduce churn using personalization & AI engagement
Expand globally in future
🧠 Why this is a great test case

This requirement will force your architecture prompt to think about:

Real-time systems (chatbot)
Scalability (10k users)
Media handling (video streaming)
AI integration (your favorite part 😄)
Payments + auth + analytics
"""

requirement2 = 'I want to build a RAG which can take PDF, word, excel, sql DB, and perform search on it'
chain = prompt | llm
response = chain.invoke({'requirement':requirement2})
print(response.content)