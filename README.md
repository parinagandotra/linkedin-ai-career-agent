# LinkedIn AI Career Agent

A multi-agent AI app that compares your resume or LinkedIn profile text with a job description. It scores the match, lists missing skills, suggests honest profile improvements and prepares interview questions.

Built with Python, the Gemini API (free tier) and Streamlit. It runs locally at no cost.

> **No scraping.** The app never accesses LinkedIn. You paste your own profile text and a job description that you copied yourself.

## What it does

- Extracts required skills, qualifications and responsibilities from a job description
- Extracts skills, projects and experience from your profile
- Compares the two and gives an evidence-based match assessment (matching, partial and missing skills)
- Suggests headline, About-section and project-description improvements without inventing experience
- Generates technical, HR and project interview questions with answer guidance based on your real profile
- Includes a mock mode that tests the whole workflow without using any API requests

## Architecture

```
          Resume / profile text        Job description text
                    |                          |
                    v                          v
            [Streamlit frontend: app.py]
                          |
                          v
              [Orchestrator: orchestrator.py]
                  |                    |
                  v                    v
      Agent 2: Profile Analyzer   Agent 1: Job Analyzer
                  \                    /
                   v                  v
                 Agent 3: Job Matcher
                     |           |
                     v           v
      Agent 4: Profile      Agent 5: Interview
          Improver              Coach
                     \           /
                      v         v
              Combined result shown in the UI

   Every agent calls Gemini through one helper (llm.py),
   which also provides mock mode.
```

## The agents

| Agent | Job | Output |
|---|---|---|
| 1. Job Description Analyzer | Extracts required skills, soft skills, qualifications, experience and responsibilities | Structured JSON |
| 2. Profile Analyzer | Extracts skills, projects, experience, strengths and missing information | Structured JSON |
| 3. Job Matcher | Compares agents 1 and 2: matching, partial and missing skills, with evidence | Structured JSON |
| 4. Profile Improver | Suggests headline, About section, skills and project rewrites; never invents facts | Structured JSON |
| 5. Interview Coach | Creates technical, HR and project questions with answers based on the real profile | Structured JSON |
| Orchestrator | Runs the agents in order, passes data between them, validates answers and combines results | Final combined result |

## What makes it agentic, and what does not

This is a coordinated workflow, not five separate chatbots. The orchestrator:

- runs agents in dependency order and passes each agent only the data it needs
- checks every agent's answer against the keys it must contain
- retries once if an answer is malformed
- stops cleanly if the free quota is exhausted, instead of retrying
- skips the improvement and interview agents when the profile has too little information (a quality gate that prevents invented content)

**Honest limit:** the order of the agents is fixed by the developer, and the agents do not choose their own tools. It is an orchestrated multi-agent workflow with decision points, not a fully autonomous agent.
## Tech stack

| Piece | Choice | Why |
|---|---|---|
| Language | Python 3.10+ (developed on 3.14) | Simple, readable, standard for AI work |
| LLM | Gemini API, free tier (`gemini-3.1-flash-lite`) | No billing needed for the free tier |
| SDK | `google-genai` (Google's official Gemini SDK) | Official, simple client |
| Agents | Plain Python functions | No framework needed; every step stays visible and easy to debug |
| Frontend | Streamlit | A web UI written entirely in Python |
| Config | `python-dotenv` | Keeps the API key out of the code |

## Getting started (Windows)

**You need:** Python 3.10 or newer, Git, and a free Google account for the API key.

1. Clone the repository:
   ```
   git clone https://github.com/parinagandotra/linkedin-ai-career-agent.git
   cd linkedin-ai-career-agent
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com). Do not add billing details; the free tier does not need them.
5. Create a file named `.env` in the project folder with these two lines:
   ```
   GEMINI_API_KEY=your_key_here
   USE_MOCK=true
   ```
6. Start the app:
   ```
   streamlit run app.py
   ```

The app opens in your browser at `http://localhost:8501` (or the next free port it prints).

## Using the app

1. Paste your profile or resume text, and the job description.
2. Click **Analyze**.
3. Review the match analysis, profile suggestions and interview questions.

The sidebar has a **Mock mode** checkbox. It is ticked by default and returns saved sample answers without calling Gemini, so you can explore the interface at no cost. Untick it to use the real model. One full analysis uses about 5 Gemini requests. Check your current free-tier limits in Google AI Studio, because they can change.

## Testing

These run in mock mode and use no API requests:

```
python test_orchestrator.py
python test_gate.py
python test_errors.py
```

`real_test_pipeline.py` makes real Gemini calls (about 5 requests), so run it deliberately.

## Project structure

```
linkedin-ai-career-agent/
├── app.py                  Streamlit frontend
├── orchestrator.py         Coordinates the agents, validation, retry and quality gate
├── llm.py                  The single place that calls Gemini, plus mock mode
├── agents/
│   ├── job_analyzer.py
│   ├── profile_analyzer.py
│   ├── job_matcher.py
│   ├── profile_improver.py
│   └── interview_coach.py
├── requirements.txt
└── .env                    Your secrets (never committed)
```

## Zero-cost design and safety

- Uses only the Gemini free tier. No paid APIs, hosting or databases.
- If the free quota is exhausted, the app stops and says so. It never switches to a paid model.
- The API key lives in `.env`, which is excluded from Git by `.gitignore`. Never commit it.
- The app runs on your own computer. Nothing is stored or uploaded other than the text you paste, which is sent to the Gemini API to produce the analysis.

## Limitations

- AI output can be wrong. Prompts reduce invented details but cannot guarantee zero, so review every suggestion and add only what is true about you.
- The match score is an AI estimate and can vary between runs.
- Free-tier limits and available models can change over time.
- The quality gate uses a simple threshold: profiles with very little information skip the improvement and interview agents.
- Nothing is saved between runs, and there is no database.

## Author

Built by [Parina Gandotra](https://github.com/parinagandotra) as a hands-on project to learn agentic AI.