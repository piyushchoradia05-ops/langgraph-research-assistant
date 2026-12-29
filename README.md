# Autonomous Multi-Agent Research Assistant

Stateful multi-agent research workflow built with LangGraph, Ollama (llama3.2), and Streamlit.

## Architecture
- Planner -> Researcher -> Writer -> Critic
- Conditional reflection loop with revision cap
- Persistent thread memory via LangGraph MemorySaver checkpointer

## Run Locally
1. pip install -r requirements.txt
2. ollama pull llama3.2
3. streamlit run app.py
