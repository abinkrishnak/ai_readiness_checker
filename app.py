import json
from pathlib import Path

import pandas as pd
import streamlit as st

from engine import ANSWERS, PRIORITIES, STATUSES, assess, report_markdown, summary, top_actions
from questions import QUESTIONS

st.set_page_config(page_title="AI Governance Readiness Checker", layout="wide")
SAMPLES = {"Blank": None, "Weak: clinic booking AI": "weak_clinic",
           "Medium: retail support AI": "medium_retail", "Strong: logistics forecast": "strong_logistics"}
TEXT = ["company", "industry", "countries", "use_case", "data_flow"]
FLAGS = ["personal_data", "sensitive_data", "affects_people"]


def load_sample():
    name = SAMPLES[st.session_state.sample]
    data = json.loads((Path(__file__).parent / "samples" / f"{name}.json").read_text()) if name else {"profile": {}, "answers": {}}
    for k in TEXT: st.session_state[k] = data["profile"].get(k, "")
    for k in FLAGS: st.session_state[k] = data["profile"].get(k, False)
    for q in QUESTIONS:
        a = data["answers"].get(q[0], {})
        st.session_state[f"a_{q[0]}"] = a.get("answer", "No")
        st.session_state[f"e_{q[0]}"] = a.get("evidence", "")


st.title("AI Governance Readiness Checker")
st.warning("Prototype with made-up data. Do not enter real or confidential company information. "
           "This is a first-pass check, not an audit or ISO certification.")
st.selectbox("Load a made-up company", list(SAMPLES), key="sample", on_change=load_sample)

tab_in, tab_gap, tab_review = st.tabs(["1. Describe the AI setup", "2. Gap report", "3. Consultant review"])
with tab_in:
    left, right = st.columns(2)
    left.text_input("Company", key="company")
    left.text_input("Industry", key="industry")
    left.text_input("Countries", key="countries")
    right.text_input("What does the AI do?", key="use_case")
    right.text_area("Data flow (source, storage, model, output)", key="data_flow")
    st.checkbox("Uses personal data", key="personal_data")
    st.checkbox("Uses sensitive data (health, finance, children, etc.)", key="sensitive_data")
    st.checkbox("Its output affects people", key="affects_people")
    st.subheader("Controls")
    st.caption("A 'Yes' counts as Covered only if you name the evidence.")
    area = None
    for qid, a, ref, _core, question, expected, _fix in QUESTIONS:
        if a != area:
            st.markdown(f"**{a}**"); area = a
        c1, c2, c3 = st.columns([4, 2, 3])
        c1.write(f"{qid}. {question}")
        c2.radio(question, ANSWERS, key=f"a_{qid}", horizontal=True, label_visibility="collapsed")
        c3.text_input(f"Evidence {qid}", key=f"e_{qid}", placeholder=f"Evidence: {expected}", label_visibility="collapsed")

profile = {k: st.session_state.get(k) for k in TEXT + FLAGS}
answers = {q[0]: {"answer": st.session_state.get(f"a_{q[0]}", "No"), "evidence": st.session_state.get(f"e_{q[0]}", "")} for q in QUESTIONS}
rows = assess(profile, answers)

with tab_gap:
    counts = summary(rows)
    for col, (label, value) in zip(st.columns(3), counts.items()):
        col.metric(label, f"{value} / {len(rows)}")
    st.subheader("Fix first")
    actions = top_actions(rows)
    for i, r in enumerate(actions, 1):
        st.write(f"{i}. **{r['Priority']}**: {r['Action']}  ({r['Area']}, {r['ISO 42001 pointer']})")
    if not actions: st.success("No open gaps in this checklist.")
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")

with tab_review:
    st.write("The tool suggests. The consultant decides. Change Status or Priority and add a note saying why.")
    frame = pd.DataFrame(rows)
    frame["Consultant note"] = ""
    # A new key whenever the input changes, so old edits never attach to new data.
    key = "edit_" + str(abs(hash(json.dumps([profile, answers], sort_keys=True))))
    edited = st.data_editor(
        frame[["ID", "Area", "Check", "Status", "Priority", "Why", "Action", "Consultant note"]],
        hide_index=True, width="stretch", key=key, disabled=["ID", "Area", "Check", "Why", "Action"],
        column_config={"Status": st.column_config.SelectboxColumn(options=STATUSES, required=True),
                       "Priority": st.column_config.SelectboxColumn(options=PRIORITIES, required=True)})
    final = edited.fillna("").to_dict("records")
    fixes = {r["ID"]: r["Action"] for r in rows}
    no_note, inconsistent = [], []
    for old, new in zip(rows, final):
        if (old["Status"], old["Priority"]) != (new["Status"], new["Priority"]) and not new["Consultant note"].strip():
            no_note.append(new["ID"])
        if (new["Status"] == "Covered") != (new["Priority"] == "-"):
            inconsistent.append(new["ID"])
        if new["Status"] != "Covered" and not new["Action"]:
            new["Action"] = next(q[6] for q in QUESTIONS if q[0] == new["ID"])
    reviewer = st.text_input("Reviewer name")
    confirmed = st.checkbox("I have reviewed every line.", key="ok_" + key)
    if no_note: st.error("Add a note for each changed line: " + ", ".join(no_note))
    if inconsistent: st.error("Covered must have priority '-', and a gap needs High, Medium or Low: " + ", ".join(inconsistent))
    ready = bool(reviewer.strip() and confirmed and not no_note and not inconsistent)
    st.download_button("Download reviewed report", report_markdown(profile, final, reviewer) if ready else "",
                       "readiness_report.md", disabled=not ready)
