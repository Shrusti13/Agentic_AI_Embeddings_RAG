# Agentic AI and Machine Learning Ops for Deployable AI Systems


This repository holds everything you need for the hands-on labs and the session slides. All labs use free tools and **synthetic documents only**.

---

## 1. Modules at a glance

| Module | Topic | Hands-on |
| --- | --- | --- |
| 1 | AI reality check: what works, what fails, LLMs, workflows and agents | Lab 0 · Hello, model |
| 2 | Embeddings and RAG: giving AI your own knowledge | Lab 1 · Policy Q&A |
| 3 | Agents that use tools: from chatbot to agentic engineering | Lab 2 · Tool-using agent |
| 4 | Beyond the demo: MCP, multi-agent systems, security, the Microsoft stack | Security demo + optional Lab 3 |


---

## 2. How to read this repository

```
Agentic_AI_Embeddings_RAG/
├── Lab_Files/
│   ├── Lab0_Hello_LLM.ipynb       Module 1: connect to a model
│   ├── Lab1_RAG_policy.ipynb      Module 2: build, break and fix RAG
│   └── Lab2_Agent_tools.ipynb     Module 3: an agent that uses tools
├── Presentation/                  Session slide deck (.pptx)
└── Readme.md                      This file
```

Suggested order:

1. Read this page, then complete the **prerequisites** in section 3.
2. Open the notebooks **in the order Lab 0, Lab 1, Lab 2**. Each one builds on the last (same key, same setup).
3. During the session, follow the slides. Each module goes: problem, concept, how it connects to the lab, prerequisites, lab steps, takeaways.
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

| Lab | What you do |
| --- | --- |
| Lab 0 · Hello, model | Connect to a model, ask a question, read the tokens used and seconds taken. Then ask the same question three times at two temperatures, and ask once with and once without a document. |
| Lab 1 · Policy Q&A | See meaning as distance, then chunk and embed a synthetic college policy, retrieve, answer four fixed questions. Then change one setting at a time and see what breaks. |
| Lab 2 · Tool-using agent | An agent built with Microsoft Agent Framework checks attendance eligibility (42 of 60 classes against a 75% rule) using two tools: `attendance_percent` and `classes_needed`. Read its tool-call trace, try the "break it" experiments, then see the same loop written by hand with the `openai` library (Part F). |
| Lab 3 (optional, take-home) | Serve the same tools over MCP from your laptop. |

Notes:
- Lab 1 downloads a small embedding model (about 90 MB) on the first run.
- Lab 2 installs Microsoft Agent Framework with `pip`. Do not interrupt the install. If the framework cells fail, run Part F at the end of the notebook instead.

### Common errors

| You see | What to do |
| --- | --- |
| `NameError` | A cell was skipped. Run all cells above, in order. |
| 401 or "key rejected" | Paste the key again, with no spaces. |
| 404 "model not found" | Providers rename models. Copy a current model name into the settings cell and rerun. |
| Slow first run in Lab 1 | The embedding model is downloading. Wait. |

---

## 5. Presentation

- The session slide deck (`.pptx`) is in the [`Presentation/`](./Presentation/) folder. Download it and open it in PowerPoint (or upload it to Google Slides).

---

## 6. Videos used in the session

These videos are part of the session. Watching them in advance is optional.

| Module | Video | Link |
| --- | --- | --- |
| Module 1 · How LLMs work (optional) | *Large Language Models explained briefly* (3Blue1Brown, about 8 min) | https://www.youtube.com/watch?v=LPZh9BOjkQs |
| Module 2 · RAG (optional) | *What is Retrieval-Augmented Generation (RAG)?* (IBM Technology, about 7 min) | https://www.youtube.com/watch?v=T-D1OfcDW1M |
| Module 3 · Agents that use tools | *AI agents explained* (Google Cloud) | https://www.youtube.com/watch?v=d0wUM8hIaxE |
| Module 4 · MCP | *How Model Context Protocol (MCP) actually works* (Google Cloud Tech) | https://www.youtube.com/watch?v=cGuyrANVi4A |
| Module 4 · Security | *MCP Security: The Exploit Playbook (And How to Stop Them)* (Vitor Balocco) | https://www.youtube.com/watch?v=xsiQRePC5-s |
| Module 4 · Reliability (additional) | *The AI Agent Path to Prod: Building for Reliability* (Max Tkacz, WeAreDevelopers World Congress 2025) | https://www.wearedevelopers.com/videos/1523-the-ai-agent-path-to-prod-building-for-reliability |

While watching the security video, note which leg of the "lethal trifecta" (private data, untrusted content, a way out) each example removes.

Modules 1 and 2 use a live demo, a short chat poll and discussion. Each has one optional clip, played only if the module is ahead of time.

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