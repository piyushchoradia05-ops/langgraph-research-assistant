cd "$HOME\Desktop\langgraph-research-assistant"

Set-Content -Path requirements.txt -Value "streamlit`nlangchain-core`nlangchain-ollama`nlanggraph"
Set-Content -Path README.md -Value "# Autonomous Multi-Agent Research Assistant`n`nStateful multi-agent research workflow built with LangGraph, Ollama (llama3.2), and Streamlit.`n`n## Architecture`n- Planner -> Researcher -> Writer -> Critic`n- Conditional reflection loop with revision cap`n- Persistent thread memory via LangGraph MemorySaver checkpointer`n`n## Run Locally`n1. pip install -r requirements.txt`n2. ollama pull llama3.2`n3. streamlit run app.py"

git init
git add app.py requirements.txt README.md
git commit -m "Initial commit: LangGraph Multi-Agent Research Assistant"
git branch -M main
git remote add origin https://github.com/piyushchoradia05-ops/langgraph-research-assistant.git
git push -u origin main