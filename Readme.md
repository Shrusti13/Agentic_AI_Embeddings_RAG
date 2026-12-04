# Agentic AI and Machine Learning Ops for Deployable AI Systems


This repository holds everything you need for the hands-on labs and the session slides. All labs use free tools and **synthetic documents only**.

---

## Quick links

| What | Where | Open in Colab |
| --- | --- | --- |
| 📘 **Session Guide** (start here: schedule, checklist, lab steps, help) | [`Session_Guide/index.html`](./Session_Guide/index.html) · [view in browser](https://htmlpreview.github.io/?https://github.com/Shrusti13/Agentic_AI_Embeddings_RAG/blob/main/Session_Guide/index.html) | – |
| Lab 0 · Same question, six runs | [`Lab0_Same_Question_Six_Runs.ipynb`](./Lab_Files/Lab0_Same_Question_Six_Runs.ipynb) | [Open ↗](https://colab.research.google.com/github/Shrusti13/Agentic_AI_Embeddings_RAG/blob/main/Lab_Files/Lab0_Same_Question_Six_Runs.ipynb) |
| Lab 1 · Build, break and score a RAG pipeline | [`Lab1_RAG_Build_Break_Score.ipynb`](./Lab_Files/Lab1_RAG_Build_Break_Score.ipynb) | [Open ↗](https://colab.research.google.com/github/Shrusti13/Agentic_AI_Embeddings_RAG/blob/main/Lab_Files/Lab1_RAG_Build_Break_Score.ipynb) |
| Lab 2 · An agent with tools | [`Lab2_Agent_tools.ipynb`](./Lab_Files/Lab2_Agent_tools.ipynb) | [Open ↗](https://colab.research.google.com/github/Shrusti13/Agentic_AI_Embeddings_RAG/blob/main/Lab_Files/Lab2_Agent_tools.ipynb) |
| 🏠 **Try It Yourself** · LMS Course Assistant (take-home) | [`TryItYourself/`](./Lab_Files/TryItYourself/) | [Open ↗](https://colab.research.google.com/github/Shrusti13/Agentic_AI_Embeddings_RAG/blob/main/Lab_Files/TryItYourself/LMS_Course_Assistant_Lab.ipynb) |
| Slides | [`Presentation/`](./Presentation/) | – |

> **Session Guide:** the guide is a single HTML page. Use the *view in browser* link above, or download `index.html` and open it in Chrome.

---

## 1. Modules at a glance

| Module | Topic | Hands-on |
| --- | --- | --- |
| 1 | AI reality check: what works, what fails, LLMs, workflows and agents | Lab 0 · Same question, six runs |
| 2 | Embeddings and RAG: giving AI your own knowledge | Lab 1 · Build, break and score a RAG pipeline |
| 3 | Agents that use tools: from chatbot to agentic engineering | Lab 2 · An agent with tools |
| 4 | Beyond the demo: MCP, multi-agent systems, security, the Microsoft stack | Security demo + Try It Yourself take-home lab |


---

## 2. How to read this repository

```
Agentic_AI_Embeddings_RAG/
├── Session_Guide/
│   └── index.html                        Session guide: schedule, checklist, lab steps, help
├── Lab_Files/
│   ├── Lab0_Same_Question_Six_Runs.ipynb Module 1: one question, six runs, a pass rate
│   ├── Lab1_RAG_Build_Break_Score.ipynb  Module 2: build, break and score RAG
│   ├── Lab2_Agent_tools.ipynb            Module 3: an agent that uses tools
│   ├── TryItYourself/                    Take-home: LMS Course Assistant
│   │   ├── LMS_Course_Assistant_Lab.ipynb   The take-home notebook
│   │   ├── lms_course_pages.txt             Synthetic LMS course pages (for RAG)
│   │   ├── lms_activity.csv                 Synthetic LMS activity report (S01 to S30)
│   │   └── lms_server.py                    Read-only MCP server over the activity report
│   └── legacy/                           Earlier versions of the labs (for reference only)
├── Presentation/                         Session slide deck (.pptx and .pdf)
└── Readme.md                             This file
```

Suggested order:

1. Open the **[Session Guide](./Session_Guide/index.html)** and complete the **prerequisites** in section 3.
2. Open the notebooks **in the order Lab 0, Lab 1, Lab 2**. Each one builds on the last (same key, same setup).
3. During the session, follow the slides. Each module goes: problem, concept, how it connects to the lab, prerequisites, lab steps, takeaways.
4. After the session, rerun the notebooks at your own pace, try the "break it" experiments, then do the **[Try It Yourself](#5-try-it-yourself-take-home-lab)** take-home lab.

---

## 3. Lab prerequisites

Please finish these **before the session**.

- **Google account**, to open notebooks in Google Colab.
- **Free Groq account and API key**: create it at https://console.groq.com. The key is personal.
- **Modern browser**, Chrome preferred.
- **Network access.** These addresses must open on your network: `colab.research.google.com`, `console.groq.com`, `api.groq.com`, `pypi.org`, `huggingface.co`, `github.com`, `raw.githubusercontent.com`.
- **Test Lab 0 once** before the session so any access problem is found early.

Optional, to run the take-home MCP server (`lms_server.py`) on your own machine: a laptop with Python 3.10 or newer.

### Safety rules

- Never share your API key in chat, in a document or in a slide.
- Use only the synthetic documents in these labs. Do not paste real student or staff data into any free tool.
- If you used a shared computer, delete or rotate your key afterwards.

---

## 4. Running a notebook in Colab

1. Use the **Open ↗** link in [Quick links](#quick-links). Or download the `.ipynb` file and upload it at colab.research.google.com (**File → Upload notebook**).
2. Click **Connect**.
3. Save your Groq key once under Colab **Secrets** (key icon, name `GROQ_API_KEY`, notebook access on), or paste it when asked. It stays hidden.
4. Run the cells **in order from the top**.

### Lab summary

| Lab | What you do |
| --- | --- |
| Lab 0 · Same question, six runs | Ask one question six times, score every answer automatically and read the pass rate. "It looked fine once" is not a test. |
| Lab 1 · Build, break and score a RAG pipeline | Chunk and embed a synthetic college policy, retrieve, and answer four fixed questions. Then change one setting at a time, break it on purpose, and read the scorecard. |
| Lab 2 · An agent with tools | An agent built with Microsoft Agent Framework checks attendance eligibility (42 of 60 classes against a 75% rule) using two tools: `attendance_percent` and `classes_needed`. Read its tool-call trace, try the "break it" experiments, then see the same loop written by hand with the `openai` library (Part F). |
| Try It Yourself (take-home) | Build an LMS Course Assistant end to end. See [section 5](#5-try-it-yourself-take-home-lab). |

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

## 5. Try It Yourself (take-home lab)

**LMS Course Assistant**, about 2 hours, can be split over sessions. Folder: [`Lab_Files/TryItYourself/`](./Lab_Files/TryItYourself/) · [Open in Colab ↗](https://colab.research.google.com/github/Shrusti13/Agentic_AI_Embeddings_RAG/blob/main/Lab_Files/TryItYourself/LMS_Course_Assistant_Lab.ipynb)

You build a small assistant over your Learning Management System (Moodle, Canvas, Blackboard or similar) with two roles:

| Role | Question | Built from |
| --- | --- | --- |
| Student-facing | "What is the late penalty?" | **RAG** over the exported course pages |
| Instructor-facing | "Which students are at risk? Draft a message for them." | An **agent** with **tools** over the LMS activity report, with **approval before any message is sent** |

| Part | Idea |
| --- | --- |
| 1 | Response, tokens and cost: the model guesses without course context |
| 2 | Embeddings: match a student's wording to the right LMS page |
| 3 | Chunks: how chunk size changes what is found |
| 4 | RAG: retrieve, then answer and name the source page |
| 5 | Tools and the agent loop: exact look-ups on LMS data |
| 6 | Approval and guardrails: messages held until the instructor approves |
| 7 | MCP: offer the same read-only tools through a standard server (`lms_server.py`) |
| 8 | Evaluate and break it: a fixed test set, a reference answer, and an indirect prompt injection |

Files in the folder:

| File | Purpose |
| --- | --- |
| [`LMS_Course_Assistant_Lab.ipynb`](./Lab_Files/TryItYourself/LMS_Course_Assistant_Lab.ipynb) | The take-home notebook. Start here. |
| [`lms_course_pages.txt`](./Lab_Files/TryItYourself/lms_course_pages.txt) | Synthetic course pages: syllabus, late policy, submission guide, assignment briefs, forum FAQ, intervention policy |
| [`lms_activity.csv`](./Lab_Files/TryItYourself/lms_activity.csv) | Synthetic activity report, one row per student (S01 to S30) |
| [`lms_server.py`](./Lab_Files/TryItYourself/lms_server.py) | Read-only MCP server. Run locally with `pip install mcp` then `python lms_server.py` (needs `lms_activity.csv` in the same folder) |

At the end, the notebook asks you to write **six lines** (scorecard, what broke, reference check, a surprising tool call, where a person must approve, and one real LMS task you would automate next).

> All data is synthetic. To use your own LMS later, first agree with your IT and data-protection team what may be exported, and remove names and personal identifiers.

---

## 6. Presentation

- The session slide deck (`.pptx`, plus a `.pdf` of Modules 1 and 2) is in the [`Presentation/`](./Presentation/) folder. Download it and open it in PowerPoint (or upload it to Google Slides).

---

## 7. Videos used in the session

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

## 8. Sources used in the session

Case studies (company-reported figures):
- Air India AI.g, IndiGo 6Eskai, MEO ChatGOC, Telstra, Dentsu and the University of Sydney Cogniti, all from Microsoft customer stories.

Microsoft Learn documentation for Module 4:
- Microsoft Agent Framework overview
- Foundry Agent Service overview
- Foundry guardrails overview
- Copilot Studio: extend an agent with MCP

Embedding model: `sentence-transformers/all-MiniLM-L6-v2`.

---

## 9. Feedback

Feedback form: **[FEEDBACK LINK]**