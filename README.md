# Multi-Agent Research Assistant

> A production-deployed, 4-agent LangGraph pipeline that answers any business question with real-time web research and a structured, cited report — containerized with Docker and live on AWS EC2.

**Live demo:** `http://13.60.185.72:8501`

---

## Architecture

```
User Query
    │
    ▼
┌─────────────┐
│   Planner   │  Breaks query into research tasks
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Searcher   │  Tavily real-time web search per task
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Analyst   │  Synthesizes findings across sources
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Writer    │  Produces structured, cited report
└─────────────┘
       │
       ▼
  Final Report
```

Agents collaborate through a shared `TypedDict` state graph managed by LangGraph. Each agent is isolated by responsibility — enabling independent testing, swapping, and retry logic on failure.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Agent orchestration | LangGraph 1.2+ |
| LLM | Llama 3.3 70B via Groq API |
| Web search | Tavily API |
| Frontend | Streamlit |
| Backend framework | LangChain |
| Containerization | Docker |
| Cloud deployment | AWS EC2 (Ubuntu 24.04) |

---

## BCG-Style Impact

- Reduces research time from **2–3 hours** (manual) to **~60 seconds** (automated)
- Handles multi-step business questions across **4 specialized agents** with zero human-in-the-loop
- Production-ready: containerized, cloud-deployed, API-key secured, publicly accessible endpoint

---

## Project Structure

```
research-agent/
├── app.py              # Streamlit UI
├── main.py             # LangGraph graph builder
├── state.py            # Shared TypedDict state
├── agents/
│   ├── planner.py      # Task decomposition agent
│   ├── searcher.py     # Tavily web search agent
│   ├── analyst.py      # Synthesis agent
│   └── writer.py       # Report generation agent
├── Dockerfile          # Container definition
├── requirements.txt    # Python dependencies
└── .env                # API keys (not committed)
```

---

## Run Locally

### Without Docker

```bash
git clone https://github.com/prachi2526/research-agent.git
cd research-agent
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your API keys
streamlit run app.py
```

### With Docker

```bash
git clone https://github.com/prachi2526/research-agent.git
cd research-agent
cp .env.example .env  # Add your API keys
docker build -t research-agent .
docker run -p 8501:8501 --env-file .env research-agent
```

Open `http://localhost:8501`

---

## Deploy to AWS EC2

```bash
# 1. SSH into your EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# 2. Clone and enter the repo
git clone https://github.com/prachi2526/research-agent.git
cd research-agent

# 3. Add your API keys
nano .env

# 4. Build and run
docker build -t research-agent .
docker run -d -p 8501:8501 --env-file .env --name research-agent research-agent
```

Open `http://your-ec2-ip:8501` — make sure port 8501 is open in your EC2 security group.

---

## Environment Variables

Create a `.env` file with:

```
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your keys at:
- Groq: https://console.groq.com
- Tavily: https://tavily.com

---

## Example Queries

- *What are the risks in the Indian EV market in 2025?*
- *How is generative AI changing investment banking?*
- *What is the competitive landscape for B2B SaaS in Southeast Asia?*

---

## Author

**Prachi Gautam Tambe** — Forward Deployed AI Engineer  
[GitHub](https://github.com/prachi2526) · prachitambe97@gmail.com