# Agentic AI and Machine Learning Ops for Deployable AI Systems


This repository holds everything you need for the hands-on labs and the session slides. All labs use free tools and **synthetic documents only**.

---

## 1. The day at a glance

| Time (IST) | Module | Lab |
| --- | --- | --- |
| 10:00–11:30 | 1 · AI Reality Check: what works, what fails, LLMs, workflows and agents | Lab 0 · Hello, model | |
| 11:45–13:15 | 2 · Embeddings and RAG: giving AI your own knowledge | Lab 1 · Policy Q&A | |
| 14:00–15:30 | 3 · Agents that use tools: from chatbot to agentic engineering | Lab 2 · Tool-using agent ||
| 15:45–17:15 | 4 · Beyond the demo: MCP, multi-agent systems, security, the Microsoft stack | Speaker demo + optional Lab 3 |


---

## 2. How to read this repository

```
Agentic_AI_Embeddings_RAG/
├── Lab_Files/
│   ├── Lab0_Hello_LLM.ipynb       Module 1: connect to a model
│   ├── Lab1_RAG_policy.ipynb      Module 2: build, break and fix RAG
│   └── Lab2_Agent_tools.ipynb     Module 3: an agent that uses tools
├── Presentation/                  Slides for the day
└── Readme.md                      This file
```

Suggested order:

1. Read this page, then complete the **prerequisites** in section 3.
2. Open the notebooks **in the order Lab 0, Lab 1, Lab 2**. Each one builds on the last (same key, same setup).
3. During the session, follow the slides. Each module goes: problem, concept, how it connects to the lab, prerequisites, lab steps, lab time, takeaways.
4. After the session, rerun the notebooks at your own pace and try the "break it" experiments.

---

## 3. Lab prerequisites

Please finish these **before the session**.

- **Google account**, to open notebooks in Google Colab.
- **Free Groq account and API key**: create it at https://console.groq.com. The key is personal.
- **Modern browser**, Chrome preferred.
- **Network access.** These addresses must open on your network: `colab.research.google.com`, `console.groq.com`, `api.groq.com`, `pypi.org`, `huggingface.co`.
- **Test Lab 0 once** before the session so any access problem is found early.

Optional, for the take-home Lab 3 only: a laptop with Python 3.10 or newer.

### Safety rules

- Never share your API key in chat, in a document or in a slide.
- Use only the synthetic documents in these labs. Do not paste real student or staff data into any free tool.
- If you used a shared computer, delete or rotate your key afterwards.

---

## 4. Running a notebook in Colab

1. Open the `.ipynb` file on GitHub and choose **Open in Colab**. Or go to colab.research.google.com, choose **GitHub**, and paste the repository address.
2. Click **Connect**.
3. Run the cells **in order from the top**.
4. When asked, paste your Groq key. It stays hidden.

### Lab summary

| Lab | What you do | Time |
| --- | --- | --- |
| Lab 0 · Hello, model | Connect to a model, ask a question, read the tokens used and seconds taken. | about 20 min |
| Lab 1 · Policy Q&A | Chunk and embed a synthetic college policy, retrieve, answer four fixed questions. Then change one setting at a time and see what breaks. | about 30 min |
| Lab 2 · Tool-using agent | An agent designs an RC low-pass filter using two tools. Read its trace, then write the loop by hand. | about 30 min |
| Lab 3 (optional) | Serve the same two tools over MCP from your laptop. File: `rc_server.py`. | take-home |

Notes:
- Lab 1 downloads a small embedding model (about 90 MB) on the first run. This takes a minute or two.
- Lab 2 installs Microsoft Agent Framework with `pip`. Do not interrupt the install.

### Common errors

| You see | What to do |
| --- | --- |
| `NameError` | A cell was skipped. Run all cells above, in order. |
| 401 or "key rejected" | Paste the key again, with no spaces. |
| 404 "model not found" | Providers rename models. Copy a current model name into the settings cell and rerun. |
| Slow first run in Lab 1 | The embedding model is downloading. Wait. |

---

## 5. Presentation

- Slides is in the `Presentation/` folder.

---

## 6. Videos used in the session

Videos are played by the speakers during the session. You do not need to watch them in advance.

| When | Video | Notes |
| --- | --- | --- |
| Module 3, concepts (optional) | Jeff Su, *AI Agents, Clearly Explained* | about 2-minute clip |
| Module 4, video block (one of two) | Max Tkacz, *The AI Agent Path to Prod: Building for Reliability* (WeAreDevelopers World Congress 2025) | about 18 minutes of chapters on reliability |
| Module 4, video block (one of two) | Vitor Balocco, *MCP Security: The Exploit Playbook and How to Stop Them* (MLOps Community, Nov 2025) | about 15 minutes, security |

Add the video links here:

 **https://www.wearedevelopers.com/videos/1523-the-ai-agent-path-to-prod-building-for-reliability**
**https://home.mlops.community/public/videos/mcp-security-the-exploit-playbook-and-how-to-stop-them-vitor-balocco-2025-11-25**

Modules 1 and 2 use a short chat poll and discussion instead of a video.

---

## 7. Sources used in the session

Case studies (company-reported figures):
- Air India AI.g, IndiGo 6Eskai, MEO ChatGOC, Telstra, Dentsu and the University of Sydney Cogniti, all from Microsoft customer stories.

Microsoft Learn documentation for Module 4:
- Microsoft Agent Framework overview
- Foundry Agent Service overview
- Foundry guardrails overview
- Copilot Studio: extend an agent with MCP

Embedding model: `sentence-transformers/all-MiniLM-L6-v2`.

---

## 8. Feedback

Feedback form: **[FEEDBACK LINK]**