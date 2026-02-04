## LLM Used
This project uses Ollama with the LLaMA 3 model running locally.
No external LLM API key or billing is required.

### Setup
- Install Ollama from https://ollama.com
- Run `ollama pull llama3`

AI Operations Assistant

An AI-powered multi-agent system that converts natural language tasks into structured plans, executes real API calls, and returns verified responses.

Built as part of a GenAI AI Operations Assistant assignment.

🧠 Architecture Overview

This project follows a multi-agent architecture:

Planner Agent
Uses an LLM to break a user request into structured steps and select the required tools.

Executor Agent
Executes each step by calling real external APIs.

Verifier Agent
Reviews tool outputs and generates a clean, human-readable final response.

Flow:
User Request → Planner → Executor → Verifier → Final Answer

🛠 Tech Stack
Component	Technology
Backend API	FastAPI
LLM Runtime	Ollama (local)
Model Used	LLaMA 3
Weather Data	OpenWeatherMap API
News Data	NewsAPI
Language	Python 3.10+
📂 Project Structure
ai_ops_assistant/
├── agents/
│   ├── planner.py
│   ├── executor.py
│   └── verifier.py
├── llm/
│   ├── ollama_client.py
│   └── openai_client.py
├── tools/
│   ├── weather_tool.py
│   └── news_tool.py
├── main.py
├── requirements.txt
├── README.md
└── .env.example

⚙️ Setup Instructions
1️⃣ Clone the project
git clone <your-repo-url>
cd ai_ops_assistant

2️⃣ Create a virtual environment
python -m venv venv


Activate it:

Windows

venv\Scripts\activate


Mac/Linux

source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

🤖 Install & Run the LLM (Ollama)

This project runs LLMs locally using Ollama.

Install Ollama from: https://ollama.com

Pull the model:

ollama pull llama3


Ensure Ollama is running (it usually starts automatically)

🔑 Configure API Keys

Create a .env file in the root directory using .env.example:

WEATHER_API_KEY=your_openweathermap_key
NEWS_API_KEY=your_newsapi_key


Get API keys from:

https://openweathermap.org/api

https://newsapi.org

▶️ Run the Application

Start the FastAPI server:

uvicorn main:app --reload


Server runs at:

http://127.0.0.1:8000

🧪 Test via Swagger UI

Open in browser:

http://127.0.0.1:8000/docs


Use the POST /run-task endpoint.

Example Request
{
  "task": "What's the weather in Mumbai and latest news about AI?"
}

Example Response
{
  "message": "The current temperature in Mumbai is 28°C with smoky conditions. Here are the latest AI news headlines..."
}

✅ Assignment Requirements Coverage
Requirement	Status
Multi-agent architecture	✅ Implemented
LLM reasoning	✅ Used in Planner & Verifier
Two real APIs	✅ Weather + News
Local runnable system	✅ FastAPI server
Structured outputs	✅ JSON planning & verified response
🚀 Future Improvements

Add more tools (GitHub, stocks, Wikipedia)

Add caching for API responses

Add conversation memory

Parallel tool execution

Deploy to cloud (Render/AWS)

👨‍💻 Author

Developed as part of a GenAI internship technical assignment.