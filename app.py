from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from uuid import uuid4

import pandas as pd
import plotly.express as px
import streamlit as st

APP_DIR = Path(__file__).parent
DATA_DIR = APP_DIR / "data"
DATA_FILE = DATA_DIR / "initiatives.json"

STATUSES = ["Idea", "Planned", "In progress", "At risk", "Completed"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]
DEPARTMENTS = ["IT", "Finance", "HR", "Operations", "Sales", "Other"]

SAMPLE_DATA = [
    {
        "id": str(uuid4())[:8],
        "name": "Monthly Report Automation",
        "department": "Finance",
        "owner": "Finance Transformation Team",
        "problem": "Monthly reporting takes several hours and requires repetitive manual consolidation.",
        "solution": "Automate data consolidation and generate a standardized monthly report.",
        "status": "In progress",
        "priority": "High",
        "progress": 60,
        "start_date": "2026-12-01",
        "target_date": "2027-02-15",
        "estimated_hours_saved": 12,
        "ai_analysis": ""
    },
    {
        "id": str(uuid4())[:8],
        "name": "Employee Knowledge Assistant",
        "department": "HR",
        "owner": "HR Digitalization Team",
        "problem": "Employees spend time searching for answers to common internal process questions.",
        "solution": "Create a searchable knowledge assistant using approved internal documentation.",
        "status": "Planned",
        "priority": "Medium",
        "progress": 10,
        "start_date": "2027-01-05",
        "target_date": "2027-03-30",
        "estimated_hours_saved": 8,
        "ai_analysis": ""
    },
    {
        "id": str(uuid4())[:8],
        "name": "Operations Data Quality Checks",
        "department": "Operations",
        "owner": "Operations Analytics",
        "problem": "Data issues are often discovered late, creating rework in operational reports.",
        "solution": "Introduce a repeatable set of validation checks and an issue log.",
        "status": "At risk",
        "priority": "Critical",
        "progress": 35,
        "start_date": "2026-11-20",
        "target_date": "2027-01-31",
        "estimated_hours_saved": 6,
        "ai_analysis": ""
    },
    {
        "id": str(uuid4())[:8],
        "name": "Digital Workshop Learning Hub",
        "department": "IT",
        "owner": "Digital Enablement Team",
        "problem": "Workshop materials and follow-up resources are spread across different locations.",
        "solution": "Create a central page with workshop materials, FAQs and action items.",
        "status": "Completed",
        "priority": "Low",
        "progress": 100,
        "start_date": "2026-10-01",
        "target_date": "2026-11-30",
        "estimated_hours_saved": 3,
        "ai_analysis": ""
    },
]


def ensure_data_file() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text(json.dumps(SAMPLE_DATA, indent=2), encoding="utf-8")


def load_initiatives() -> list[dict]:
    ensure_data_file()
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        st.error("The data file could not be read. Check data/initiatives.json.")
        return []


def save_initiatives(items: list[dict]) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    DATA_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")


def to_dataframe(items: list[dict]) -> pd.DataFrame:
    if not items:
        return pd.DataFrame()
    df = pd.DataFrame(items)
    df["progress"] = pd.to_numeric(df["progress"], errors="coerce").fillna(0)
    df["estimated_hours_saved"] = pd.to_numeric(
        df["estimated_hours_saved"], errors="coerce"
    ).fillna(0)
    return df


st.set_page_config(
    page_title="InitiativeFlow | Digital Transformation Tracker",
    page_icon="💡",
    layout="wide",
)

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }

    [data-testid="stMetric"] {
        background: #F4F7FA;
        border: 1px solid #E1E8EF;
        padding: 20px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #526477;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #17365D;
        font-weight: 700;
    }

    h1, h2, h3 {
        color: #17365D;
    }

    [data-testid="stSidebar"] {
        background-color: #F4F7FA;
    }

    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.markdown(
    """
    <style>
    .block-container {padding-top: 1.8rem; padding-bottom: 2rem;}
    div[data-testid="stMetric"] {
        background: #f5f7fb;
        border: 1px solid #e6eaf1;
        padding: 14px 16px;
        border-radius: 12px;
    }
    .small-note {color: #667085; font-size: 0.88rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

items = load_initiatives()
df = to_dataframe(items)

with st.sidebar:
    st.title("💡 InitiativeFlow")
    st.caption("AI-assisted digital transformation tracker")
    page = st.radio(
        "Workspace",
        ["Overview", "Initiatives", "AI Assistant", "About"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Prototype • Sample data is fictional")
    if st.button("Restore demo data", use_container_width=True):
        save_initiatives(SAMPLE_DATA.copy())
        st.success("Demo data restored.")
        st.rerun()

st.title("InitiativeFlow")
st.caption("A simple workspace to capture, track and communicate digital initiatives.")

if page == "Overview":
    st.subheader("Program overview")
    if not items:
        st.info("No initiatives yet. Add your first initiative from the Initiatives page.")
    else:
        total = len(items)
        completed = sum(x.get("status") == "Completed" for x in items)
        active = sum(x.get("status") == "In progress" for x in items)
        at_risk = sum(x.get("status") == "At risk" for x in items)
        hours = sum(float(x.get("estimated_hours_saved", 0) or 0) for x in items)

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Total initiatives", total)
        c2.metric("Completed", completed)
        c3.metric("In progress", active)
        c4.metric("At risk", at_risk)
        c5.metric("Potential hours saved / week", f"{hours:g}")

        left, right = st.columns([1, 1])
        with left:
            st.markdown("#### Initiatives by status")
            status_counts = (
                df["status"].value_counts().reindex(STATUSES, fill_value=0)
                .rename_axis("Status").reset_index(name="Count")
            )

            fig = px.bar(
                status_counts, x="Status", y="Count", color="Status",
                category_orders={"Status": STATUSES},
                color_discrete_map={
                    "Idea": "#94A3B8",
                    "Planned": "#60A5FA",
                    "In Progress": "#17365D",
                    "At Risk": "#D97706",
                    "Completed": "#0D9488",
                },
                title=None,
            )

            fig.update_layout(showlegend=False, margin=dict(l=10, r=10, t=20, b=10))

            st.plotly_chart(fig, use_container_width=True)



        with right:
            st.markdown("#### Progress by initiative")
            progress_df = df[["name", "progress"]].sort_values("progress")
            fig = px.bar(
                progress_df, x="progress", y="name", orientation="h",
                labels={"progress": "Progress (%)", "name": ""},
                range_x=[0, 100],
            )
            fig.update_layout(margin=dict(l=10, r=10, t=20, b=10))
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Current initiative portfolio")
        display_cols = [
            "name", "department", "owner", "status", "priority",
            "progress", "target_date",
        ]
        st.dataframe(
            df[display_cols].rename(columns={
                "name": "Initiative", "department": "Department",
                "owner": "Owner", "status": "Status", "priority": "Priority",
                "progress": "Progress (%)", "target_date": "Target date",
            }),
            use_container_width=True,
            hide_index=True,
        )

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇ Download initiative portfolio (CSV)",
            data=csv,
            file_name="initiativeflow_portfolio.csv",
            mime="text/csv",
        )

elif page == "Initiatives":
    st.subheader("Initiative management")
    tab_add, tab_update, tab_delete = st.tabs(
        ["＋ Add initiative", "✎ Update initiative", "Delete initiative"]
    )

    with tab_add:
        with st.form("add_initiative_form", clear_on_submit=True):
            name = st.text_input("Initiative name", placeholder="e.g. Invoice Processing Automation")
            col1, col2 = st.columns(2)
            department = col1.selectbox("Department", DEPARTMENTS)
            owner = col2.text_input("Owner / team", placeholder="e.g. Finance Operations")
            problem = st.text_area("Problem or opportunity", placeholder="What process or challenge should be improved?")
            solution = st.text_area("Proposed solution", placeholder="What change, tool or workflow is being considered?")
            col3, col4, col5 = st.columns(3)
            priority = col3.selectbox("Priority", PRIORITIES, index=1)
            status = col4.selectbox("Status", STATUSES, index=0)
            progress = col5.slider("Progress (%)", 0, 100, 0)
            col6, col7 = st.columns(2)
            start_date = col6.date_input("Start date", value=date.today())
            target_date = col7.date_input("Target date", value=date.today())
            hours = st.number_input(
                "Estimated hours saved per week",
                min_value=0.0, max_value=10000.0, value=0.0, step=1.0,
            )
            submitted = st.form_submit_button("Add initiative", use_container_width=True)

        if submitted:
            if not name.strip():
                st.error("Please enter an initiative name.")
            elif target_date < start_date:
                st.error("Target date cannot be earlier than the start date.")
            else:
                items.append({
                    "id": str(uuid4())[:8],
                    "name": name.strip(),
                    "department": department,
                    "owner": owner.strip(),
                    "problem": problem.strip(),
                    "solution": solution.strip(),
                    "status": status,
                    "priority": priority,
                    "progress": progress,
                    "start_date": start_date.isoformat(),
                    "target_date": target_date.isoformat(),
                    "estimated_hours_saved": hours,
                    "ai_analysis": "",
                })
                save_initiatives(items)
                st.success(f"Added '{name.strip()}'.")
                st.rerun()

    with tab_update:
        if not items:
            st.info("There are no initiatives to update.")
        else:
            labels = {f"{x['name']} · {x['id']}": x["id"] for x in items}
            selected_label = st.selectbox("Choose an initiative", list(labels))
            selected_id = labels[selected_label]
            selected = next(x for x in items if x["id"] == selected_id)
            with st.form("update_initiative_form"):
                new_status = st.selectbox(
                    "Status", STATUSES,
                    index=STATUSES.index(selected.get("status", "Idea")),
                )
                new_progress = st.slider(
                    "Progress (%)", 0, 100,
                    int(selected.get("progress", 0)),
                )
                new_priority = st.selectbox(
                    "Priority", PRIORITIES,
                    index=PRIORITIES.index(selected.get("priority", "Medium")),
                )
                update_submitted = st.form_submit_button("Save changes", use_container_width=True)
            if update_submitted:
                selected["status"] = new_status
                selected["progress"] = new_progress
                selected["priority"] = new_priority
                if new_status == "Completed":
                    selected["progress"] = 100
                save_initiatives(items)
                st.success("Initiative updated.")
                st.rerun()

            st.markdown("**Current description**")
            st.write(selected.get("problem") or "No problem statement provided.")

    with tab_delete:
        if not items:
            st.info("There are no initiatives to delete.")
        else:
            labels = {f"{x['name']} · {x['id']}": x["id"] for x in items}
            selected_label = st.selectbox("Choose an initiative to delete", list(labels), key="delete_select")
            confirm = st.checkbox("I understand this will permanently remove this initiative from this local demo.")
            if st.button("Delete selected initiative", type="secondary", disabled=not confirm):
                selected_id = labels[selected_label]
                items = [x for x in items if x["id"] != selected_id]
                save_initiatives(items)
                st.success("Initiative deleted.")
                st.rerun()

elif page == "AI Assistant":
    st.subheader("AI-assisted initiative analysis")
    st.write(
        "Choose an initiative and generate a structured prompt. Use ChatGPT to "
        "analyze it, then paste the response back here to save it with the initiative."
    )
    if not items:
        st.info("Add an initiative first.")
    else:
        labels = {f"{x['name']} · {x['id']}": x["id"] for x in items}
        selected_label = st.selectbox("Select an initiative", list(labels), key="ai_select")
        selected_id = labels[selected_label]
        selected = next(x for x in items if x["id"] == selected_id)

        prompt = f"""You are supporting a corporate digital transformation program manager.

Analyze the following initiative. Use only the information provided; do not invent facts, savings, costs, owners, or deadlines. Clearly label assumptions and information gaps.

INITIATIVE
Name: {selected.get('name', '')}
Department: {selected.get('department', '')}
Owner/team: {selected.get('owner', '')}
Problem/opportunity: {selected.get('problem', '')}
Proposed solution: {selected.get('solution', '')}
Priority: {selected.get('priority', '')}
Current status: {selected.get('status', '')}
Progress: {selected.get('progress', 0)}%
Target date: {selected.get('target_date', '')}
Estimated hours saved per week (user estimate): {selected.get('estimated_hours_saved', 0)}

Please provide:
1. Executive summary (3-4 sentences).
2. Expected business benefits (distinguish confirmed facts from hypotheses).
3. Suggested implementation milestones (with no invented dates).
4. Three measurable KPIs.
5. Potential risks and mitigations.
6. Five clarification questions for the project owner.
7. A concise management update (maximum 100 words).

Keep the language professional, concise and suitable for an international corporate audience.
"""
        st.markdown("#### 1. Copy this prompt into ChatGPT")
        st.code(prompt, language="text")
        st.caption("The prompt is generated from the initiative details. It does not send data to an external AI service.")
        st.markdown("#### 2. Paste the AI-generated analysis below")
        existing = selected.get("ai_analysis", "")
        analysis = st.text_area(
            "AI analysis",
            value=existing,
            height=300,
            placeholder="Paste the response from ChatGPT here...",
        )
        if st.button("Save analysis to initiative", use_container_width=True):
            selected["ai_analysis"] = analysis
            save_initiatives(items)
            st.success("Analysis saved locally.")
            st.rerun()

        if existing:
            st.markdown("#### Saved analysis")
            st.markdown(existing)

elif page == "About":
    st.subheader("About this prototype")
    st.markdown(
        """
        **InitiativeFlow** is a demonstration prototype for organizing a small
        portfolio of digital transformation initiatives.

        **Core capabilities**
        - Capture initiatives and document the business problem and proposed solution.
        - Track status, priority, progress and target dates.
        - Monitor portfolio-level indicators and progress charts.
        - Export initiative data to CSV.
        - Generate structured prompts for AI-assisted analysis and save the resulting
          analysis with an initiative.

        **Technology**
        - Python
        - Streamlit
        - Pandas
        - Plotly
        - JSON for local prototype data storage

        **AI transparency**
        The current version uses ChatGPT as a human-in-the-loop assistant. The app
        prepares a context-specific prompt; the user copies it into ChatGPT and
        pastes the result back. No AI API connection is configured.

        **Data note**
        The initial initiatives are fictional sample records created only to
        demonstrate the interface. Replace them with clearly labeled demo scenarios
        before presenting the prototype.
        """
    )

st.divider()
st.caption("InitiativeFlow • Student-built demonstration prototype • Fictional sample data")
