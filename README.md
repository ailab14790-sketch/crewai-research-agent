# crewai-research-agent
# AI Research Agent

A single-agent research app built with CrewAI, Groq (`openai/gpt-oss-120b`),
DuckDuckGo search (`ddgs`) and Streamlit.

## Deploy on Streamlit Community Cloud
1. Upload these files to a GitHub repository.
2. Go to https://share.streamlit.io and click **Create app**.
3. Pick the repository, branch `main`, main file `app.py`.
4. In **Advanced settings**, choose Python **3.12** and add this secret:

       GROQ_API_KEY = "your-key-here"

5. Click **Deploy**.

Never write your API key in any file in this repository.
