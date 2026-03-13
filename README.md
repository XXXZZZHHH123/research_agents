# Multi-Agent Research Assistant

## 1. Overview

This project implements a **multi-agent research assistant system** using LangGraph.

The goal of the system is to automatically research a user question by coordinating multiple specialized AI agents.

Instead of relying on a single LLM response, the system uses a **collaborative agent workflow** where different agents perform different roles.

Agents collaborate in an iterative process to:

- gather information
- evaluate research quality
- identify missing aspects
- conduct additional targeted searches
- produce a final structured answer

The system demonstrates how **agent orchestration** can improve the reliability of AI-generated research.

---

## 2. System Architecture

The system uses a **Coordinator / Orchestrator architecture**.

Agents:

- **Coordinator Agent**
  - Decides which agent should act next

- **Research Agent**
  - Uses Tavily search to gather information
  - Focuses on missing research gaps

- **Critic Agent**
  - Reviews research notes
  - Identifies important knowledge gaps
  - Later verifies whether gaps are addressed

- **Summarizer Agent**
  - Produces the final research report

Workflow:

User Question
↓
Coordinator
↓
Research Agent
↓
Critic Agent
↓
(if gaps remain)
Research Agent
↓
Critic Agent
↓
Summarizer Agent
↓
Final Answer

The workflow is implemented using **LangGraph StateGraph**.

---

## 3. Key Features

- Multi-agent collaboration
- Iterative research process
- Gap-driven search refinement
- Tool usage (Tavily web search)
- Structured research output

The Critic agent identifies **specific research gaps**, which guide the Research agent to perform **targeted follow-up searches**.

---

## 4. Project Structure

research_agents/

agents/
- coordinator.py
- researcher.py
- critic.py
- summarizer.py

tools/
- search_tool.py

nodes.py  
graph.py  
state.py  
main.py  

requirements.txt  
README.md  

---

## 5. Setup Instructions

### Step 1 – Clone the repository

git clone <your-repo>
cd research_agents

### Step 2 – Create virtual environment

uv venv
source .venv/bin/activate

### Step 3 – Install dependencies

uv pip install -r requirements.txt

### Step 4 – Configure environment variables

Create a `.env` file:

MODEL_ID=your-model  
API_KEY=your-api-key  
BASE_URL=your-api-url  
TAVILY_API_KEY=your-tavily-key  

### Step 5 – Run the system

python main.py

Enter a research question when prompted.

Example:

Should Singapore expand autonomous delivery robots?

---

## 6. Example Use Case

Example query:

Should Singapore expand autonomous delivery robots?

The system will:

1. Conduct initial research
2. Identify missing aspects such as
   - public acceptance
   - regulation
   - employment impact
3. Perform additional targeted searches
4. Generate a final structured research report

---

## 7. Technologies Used

- LangGraph
- LangChain
- OpenAI-compatible LLM
- Tavily Search API
- Python 3.11+

---

## 8. Future Improvements

Possible improvements include:

- better research planning agent
- confidence scoring for research quality
- parallel search agents
- caching search results
- improved summarization structure
