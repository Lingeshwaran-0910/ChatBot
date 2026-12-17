# 🤖 AI Search Agent

An AI-powered search assistant built with **Python, Streamlit, Pydantic AI, Groq, and Tavily**.

The application allows users to enter questions or search queries and receive AI-generated answers using real-time web search through Tavily and language processing through Groq.

## 🚀 Live Demo

🔗 **[Open AI Search Agent](https://chat-bot--ai.streamlit.app/)**

## 📌 Features

- 🔍 AI-powered web search
- 🌐 Real-time information using Tavily Search
- 🤖 Groq-powered AI responses
- 💬 Chat-style interface
- 📝 Conversation history
- 🔄 Retry-friendly error handling
- ⚡ Fast and simple Streamlit interface
- 🔐 API keys stored securely using environment variables / Streamlit Secrets

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **Pydantic AI**
- **Groq**
- **Tavily**
- **python-dotenv**

## 📂 Project Structure

```text
ChatBot/
│
├── app.py
├── SearchAgent.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ How It Works

```text
User Query
    ↓
Streamlit Interface
    ↓
AI Search Agent
    ↓
Tavily Web Search
    ↓
Groq AI Model
    ↓
Generated Answer
    ↓
Displayed in Streamlit
```

## 🔑 API Keys

This project requires the following API keys:

- **Groq API Key**
- **Tavily API Key**

For local development, create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

> ⚠️ Never upload your `.env` file or API keys to GitHub.

For Streamlit Cloud deployment, add the keys in:

**Streamlit Cloud → App Settings → Secrets**

```toml
GROQ_API_KEY = "your_groq_api_key"
TAVILY_API_KEY = "your_tavily_api_key"
```

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Lingeshwaran-0910/ChatBot.git
```

### 2. Open the project folder

```bash
cd ChatBot
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file and add:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💻 Usage

1. Open the application.
2. Enter your question in the search box.
3. Submit the query.
4. The AI agent searches the web using Tavily.
5. Groq processes the information.
6. The generated answer is displayed.
7. Previous conversations can be accessed through the history section.

## ☁️ Deployment

The application is deployed using **Streamlit Cloud**.

### Live Application

**https://chat-bot--ai.streamlit.app/**

To deploy your own version:

1. Push the project to GitHub.
2. Open Streamlit Cloud.
3. Select your GitHub repository.
4. Select `app.py` as the main file.
5. Add `GROQ_API_KEY` and `TAVILY_API_KEY` under Secrets.
6. Deploy the application.

## 🔐 Security

API keys are not stored directly in the source code.

The `.gitignore` file prevents sensitive files such as `.env` from being uploaded:

```text
.env
__pycache__/
*.pyc
.venv/
venv/
```

**Important:** Never commit API keys, passwords, tokens, or other sensitive credentials to GitHub.

## 📋 Requirements

The project uses the following Python packages:

```text
streamlit
pydantic-ai
groq
tavily-python
python-dotenv
```

## 🎯 Future Improvements

- Voice-based search
- Improved conversation memory
- Source citations in answers
- Multiple AI model selection
- Dark/light theme
- Export conversation history
- User authentication
- More advanced search capabilities

## 👨‍💻 Author

**Lingeshwaran S**

Computer Science Engineering Student

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.