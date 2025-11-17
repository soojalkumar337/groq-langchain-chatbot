🚀 Simple LangChain Chatbot with Groq 

A lightweight, ultra-fast chatbot built using LangChain, Groq API, and Streamlit, fully managed using the UV package manager.

This project demonstrates a clean, modern Python workflow using UV environments, blazing-fast dependency installs, and reproducible project structure.

✨ Features
✅ Uses UV for dependency management (super fast)
✅ Chat with ultra-fast Groq LLMs
✅ Built with Streamlit
✅ Uses LangChain for prompt + chain logic
✅ Real-time streaming responses
✅ Option to load API key via .env
🧰 Tech Stack

Python 3.10+

UV Package Manager

Streamlit

Groq API

LangChain

python-dotenv

⚡ UV-Based Installation Guide

UV is a next-gen Python package manager & environment tool.
If you don’t have UV installed:

🔧 Install UV
pip install uv

🏗️ 1️⃣ Create a New UV Project
uv init groq-langchain-chatbot
cd groq-langchain-chatbot


This creates:

project/
 |--qachatbot.py
 ├─ pyproject.toml
 └─ README.md

📦 2️⃣ Install Dependencies Using UV
uv add streamlit langchain langchain-core langchain-chatmodels langchain-groq python-dotenv


UV updates pyproject.toml automatically (no requirements.txt needed 🎉)

🔑 3️⃣ Add Your Groq API Key
Option A — Using .env

Create a .env file:

GROQ_API_KEY=your_groq_api_key_here

Option B — Enter Key in UI

Streamlit sidebar allows entering API key manually.

▶️ 4️⃣ Run the App

Make sure your app.py is inside src/ or root.

Then run:

uv run streamlit run qachatbot.py


🧠 Supported Groq Models
Model	Description
llama-3.1-8b-instant	Fast + cheap
llama-3.1-70b-versatile	Strong 70B model
mixtral-8x7b	Mixture-of-experts
📁 Project Structure (UV Version)
groq-langchain-chatbot/
│
├── pyproject.toml            # Managed by UV
├── .env                      # API Key (not committed)
├── README.txt                # This file
│
└── qachatbot                # Main Streamlit app

🖥️ Usage

Run the application

Input your API key in the sidebar

Select the Groq model

Ask anything!

Responses appear in real-time with streaming

🔮 Future Enhancements

Add conversation memory

Add embedding-based RAG

Save chat history

Export chat as PDF

Add dark/light mode

🤝 Contributing

Contributions are welcome!
Feel free to submit issues or PRs to improve the app.