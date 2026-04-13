⚖️ LegalGPT – Multi-Agent Legal Assistant (CrewAI)
📌 Overview

LegalGPT is an AI-powered multi-agent legal assistant built using the CrewAI framework. It automates the process of transforming a user's plain English legal query into a structured legal document.

The system uses multiple specialized AI agents working collaboratively to:

Understand legal issues
Identify relevant laws
Fetch precedents
Generate formal legal drafts
🚀 Features
🤖 Multi-agent architecture using CrewAI
📄 Converts user queries into structured legal documents
🔍 Legal research using Penal Codes and case laws
🧠 Context-aware reasoning using LLMs
📚 Retrieval-Augmented Generation (RAG)
🌐 Simple UI using Streamlit 
⚡ Modular and scalable design
🧩 System Architecture

The system consists of 4 main AI agents:

1. Case Intake Agent
Understands user input
Extracts key legal facts
Converts plain English into structured format
2. Penal Code Research Agent
Identifies relevant legal sections
Maps case facts to applicable laws
3. Legal Precedent Agent
Searches for similar past cases
Provides supporting references
4. Document Drafting Agent
Generates formal legal documents
Combines all insights into a final output
🛠️ Tech Stack
Language: Python
Framework: CrewAI
LLM Providers: OpenAI / Groq / LLaMA (configurable)
Frontend (optional): Streamlit
Vector DB (optional): FAISS / ChromaDB
Environment Management: .env

📂 Project Structure
legal-gpt/
│── agents/
│   ├── case_intake.py
│   ├── research_agent.py
│   ├── precedent_agent.py
│   └── drafting_agent.py
│
│── tasks/
│   ├── intake_task.py
│   ├── research_task.py
│   ├── precedent_task.py
│   └── drafting_task.py
│
│── tools/
│   ├── legal_search.py
│   └── document_formatter.py
│──ipc.json
|──main.py
│── app.py              # Main entry point
│── query_vectordb.py  
|── ipc_vectordb_builder.py  
│── .env               # API keys
│── requirements.txt
│── README.md
⚙️ Installation
1. Clone the Repository
git clone https://github.com/opdenheimer/Legal-GPT
cd legal-gpt
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install Dependencies
pip install -r requirements.txt
4. Setup Environment Variables

Create a .env file and add:

OPENAI_API_KEY=your_key
GROQ_API_KEY=your_key
MODEL_NAME=llama-3.3-70b-versatile

▶️ Usage

Run the application:

python app.py

Or if using Streamlit:

streamlit run app.py
💡 Example Input
"I was fired from my job without notice after reporting harassment. What can I do?"
🧾 Output
Identified legal issue
Relevant laws (e.g., wrongful termination)
Case precedents
Draft legal complaint document

⚠️ Challenges Faced
Coordinating multiple agents effectively
Maintaining context across tasks
Handling hallucinations in legal outputs
Integrating RAG for accurate legal references
Managing API rate limits and latency

🔮 Future Improvements
✅ Add real legal database integration
✅ Improve RAG pipeline with embeddings
✅ Add multilingual support
✅ Deploy as a web app (AWS / GCP)
✅ Add user authentication & history tracking
📊 Use Cases
Legal assistance for common users
Law student research tool
Automated document drafting
Legal firm productivity enhancement
🤝 Contribution

Contributions are welcome!
Feel free to fork the repo and submit a PR.

📜 Disclaimer

This project is for educational purposes only and does not constitute professional legal advice.

👨‍💻 Author

Parth Agarwal