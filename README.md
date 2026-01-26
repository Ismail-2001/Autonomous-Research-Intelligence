# 🧠 InsightEngine AI: Autonomous Research Agent

[![Powered by DeepSeek](https://img.shields.io/badge/Powered%20by-DeepSeek-blue.svg)](https://deepseek.com/)
[![Built with LangGraph](https://img.shields.io/badge/Orchestrated%20with-LangGraph-green.svg)](https://langchain-ai.github.io/langgraph/)
[![Streamlit App](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)](https://streamlit.io/)

**InsightEngine AI** is a pro-level autonomous research assistant that goes beyond simple search snippets. It thinks, plans, scrapes, and synthesizes complex information into structured executive reports using Agentic AI patterns.

---

## 🚀 Key Features

- **Autonomous Planning**: Breaks down research objectives into strategic search nodes.
- **Deep-Dive Scraping**: Goes beyond search snippets to visit and extract full content from high-value sources.
- **Multi-Step Reasoning**: Uses a LangGraph state machine to coordinate between Planning, Searching, Scraping, and Analysis.
- **Executive Reporting**: Generates citation-rich, professional Markdown reports with methodology and key findings.
- **Premium UI**: Modern, glassmorphic dark-mode interface built with Streamlit.

---

## 🛠️ Technology Stack

- **Brain**: DeepSeek-V3 LLM (via Open-AI compatible API)
- **Framework**: LangChain & LangGraph (State Machine Orchestration)
- **Web Intelligence**: DuckDuckGo Search & Custom Web Scraper (BeautifulSoup4)
- **Interface**: Streamlit with Custom CSS injection

---

## 📂 Project Structure

```text
research_agent/
├── agent/
│   ├── research_agent.py  # Core LangGraph orchestration
│   ├── tools.py           # Custom Search & Scraper tools
│   └── prompts.py         # Specialized Agent personas
├── config/
│   └── settings.py        # Environment configuration
├── utils/
│   ├── web_scraper.py     # Deep scraping engine
│   └── text_processor.py  # Content cleaning & chunking
├── app.py                 # Premium Streamlit UI
└── requirements.txt       # Core dependencies
```

---

## ⚙️ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/InsightEngine-AI.git
cd InsightEngine-AI
```

### 2. Install dependencies
```bash
pip install -r research_agent/requirements.txt
```

### 3. Configure Environment
Create a `.env` file in the `research_agent/` directory:
```env
DEEPSEEK_API_KEY=your_key_here
```

### 4. Run the Application
```bash
streamlit run research_agent/app.py
```

---

## 🤖 Methodology: The "Agentic Loop"

1. **Strategize**: The agent creates 3 specialized queries to cover the topic from different angles.
2. **Retrieve**: Gathers high-level snippets from the web.
3. **Deep Mine**: Visually visits the top 3 URLs and extracts up to 4,000 characters of raw data per page.
4. **Synthesize**: Cross-references findings to ensure depth and accuracy.
5. **Output**: Produces a downloadable Executive Report.

---

## 📄 License
MIT License - feel free to use and enhance for your own agentic applications!
