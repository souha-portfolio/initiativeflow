# InitiativeFlow

A student-built demonstration prototype for tracking digital transformation initiatives.


## 🚀 Live Demo

Try InitiativeFlow here:

**[Open InitiativeFlow](https://initiativeflow-gjsf4xl5p5zkzjrsiffeei.streamlit.app/)**

You can explore the dashboard, manage digital transformation initiatives, track progress, and test the AI-assisted analysis workflow.

## 💻 Source Code

[View the GitHub Repository](https://github.com/souha-portfolio/initiativeflow)


## Features
- Portfolio dashboard with initiative KPIs and charts
- Add, update, and delete initiatives
- Track status, priority, progress, owner, and target date
- Export the initiative portfolio to CSV
- Generate structured prompts for AI-assisted analysis
- Save the AI-generated analysis locally with each initiative

## Tech stack
Python, Streamlit, Pandas, Plotly, JSON.

## Run locally (macOS)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## AI workflow
The prototype uses a human-in-the-loop AI workflow. It generates a prompt based on an initiative, the user runs that prompt in ChatGPT, and pastes the result back into the app. No paid API or external AI connection is required.

## Data
The initial records are fictional demo data. The app stores local records in `data/initiatives.json`.
