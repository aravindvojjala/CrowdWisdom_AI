# 🤖 CrowdWisdom AI Trading Agent

An intelligent multi-agent system that analyzes prediction market traders and recommends the best ones based on performance, niche expertise, and market signals.

---

## 🚀 Features

- 🔍 Query-based trader analysis (NBA, Politics, Weather, etc.)
- 🧠 AI-powered recommendations using CrewAI
- 📊 Real-time data from Polymarket API
- 🌐 External enrichment using Apify
- 🧾 RAG (Retrieval-Augmented Generation) for smarter insights
- 🎯 Clean Streamlit UI

---

## 🧠 System Architecture

User (Streamlit UI)
        ↓
FastAPI Backend (CrewAI Agents)
        ↓
---------------------------------
| Polymarket API | Apify | RAG |
---------------------------------

---

## 🛠️ Tech Stack

- Python
- FastAPI
- Streamlit
- CrewAI
- FAISS (Vector Search)
- Sentence Transformers
- Polymarket API
- Apify API

---

## 📂 Project Structure
```
crowdwisdom_agent/
│
├── main.py
├── agents/
│ ├── decision_agent.py
│ ├── polymarket_agent.py
│ └── kalshi_agent.py
├── config/
│ └── setting.py
├── memory/
│ ├── learning.py
│ └── memory.json
├── tools/
│ ├── rag_tool.py
│ └── apify_tool.py
│
├── app.py (Streamlit UI)
├── requirements.txt
```

---

## ⚙️ Setup Instructions (Local)

### 1. Clone Repository

```bash
git clone https://github.com/your-username/crowdwisdom-agent.git
cd crowdwisdom-agent
```
---

## 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

## 3. Install Dependencies
```bash
pip install -r requirements.txt
```
---

## 4. Add Environment Variables

Create ```.env``` file:
```</>.env
APIFY_API_KEY=your_key
OPENROUTER_API_KEY=your_key
```
---

## ▶️ Run Application
# Start Backend (Terminal 1)
```bash
uvicorn main:app --reload
```

# Start Frontend (Terminal 2)
```bash
streamlit run app.py
```
---

## 🌐 Deployment
# Backend → Render
# Frontend → Streamlit Cloud

📸 Demo

⚠️ Notes
Free Render services may sleep after inactivity
First request may take ~30 seconds

## 👨‍💻 Author
Aravind