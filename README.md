# 🤖 Research Blog Crew: Autonomous Content Engine
[![Framework](https://img.shields.io/badge/Framework-CrewAI-red)](https://crewai.com)
[![LLM](https://img.shields.io/badge/LLM-Groq%20Llama%203.3-orange)](https://groq.com)
[![Python](https://img.shields.io/badge/Python-3.11+-blue)](https://www.python.org/)
[![Manager](https://img.shields.io/badge/Package-uv-611cc1)](https://github.com/astral-sh/uv)

An advanced multi-agent system designed to automate the technical research and content creation pipeline. This project leverages **CrewAI** to orchestrate specialized agents that perform deep-dive research and synthesize findings into high-quality, publication-ready blog posts.

## 🧠 Agentic Architecture

This crew implements a **Sequential Workflow**, mimicking a professional editorial team:

1.  **Technical Researcher (`report_generator`)**: Scours the provided topic to identify technical breakthroughs, actionable insights, and 2026 industry trends.
2.  **Senior Editor (`blog_writer`)**: Consumes the technical report to draft a captivating Markdown blog post, optimizing for readability and engagement.

### The Workflow Loop
`Input Topic` ➔ `Technical Analysis` ➔ `Context Handoff` ➔ `Markdown Synthesis` ➔ `File Output`

---

## 🛠️ Tech Stack

- **Orchestration**: [CrewAI](https://crewai.com)
- **Inference Engine**: [Groq Cloud](https://groq.com/)
- **Model**: `llama-3.3-70b-versatile`
- **Environment**: [uv](https://github.com/astral-sh/uv) for lightning-fast dependency resolution.

---

## 📂 Project Structure

```text
research_blog_crew/
├── config/
│   ├── agents.yaml      # Definitions of Agent roles, goals, and backstories
│   └── tasks.yaml       # Granular task requirements and expected outputs
├── src/
│   └── research_blog_crew/
│       ├── crew.py      # Core logic and agent/task assembly
│       └── main.py      # Execution entry point and input management
├── knowledge/           # Custom data storage for RAG (Future use)
├── .env                 # Secret API Keys (Git ignored)
├── pyproject.toml       # Modern Python dependency management
└── blog_post.txt        # Final generated artifact


