"""Deterministic rules. No LLM, no network. Same input gives same output."""
from questions import QUESTIONS

ANSWERS = ["No", "Partly", "Yes"]
STATUSES = ["Missing", "Partial", "Covered"]
PRIORITIES = ["High", "Medium", "Low", "-"]


def status_for(answer, evidence):
    if answer == "Yes":
        return "Covered" if str(evidence or "").strip() else "Partial"
    return "Partial" if answer == "Partly" else "Missing"


def is_high_risk(profile):
    return bool(profile.get("affects_people") or profile.get("personal_data")
                or profile.get("sensitive_data"))


def priority_for(status, core, high_risk):
    if status == "Covered":
        return "-"
    if core and (high_risk or status == "Missing"):
        return "High"
    if core or status == "Missing" or high_risk:
        return "Medium"
    return "Low"


def why(answer, evidence, status):
    if status == "Covered":
        return "Yes, evidence: " + evidence.strip()
    if answer == "Yes":
        return "Says yes, but no evidence named"
    if answer == "Partly":
        return "Only partly in place"
    return "Not in place or not answered"


def assess(profile, answers):
    """answers: {question_id: {"answer": str, "evidence": str}}"""
    risk = is_high_risk(profile)
    rows = []
    for qid, area, ref, core, question, _expected, fix in QUESTIONS:
        given = answers.get(qid, {})
        answer, evidence = given.get("answer", "No"), given.get("evidence", "")
        status = status_for(answer, evidence)
        rows.append({"ID": qid, "Area": area, "ISO 42001 pointer": ref, "Check": question,
                     "Status": status, "Priority": priority_for(status, core, risk),
                     "Why": why(answer, evidence, status),
                     "Action": "" if status == "Covered" else fix})
    return rows


def top_actions(rows, limit=5):
    gaps = [r for r in rows if r["Status"] != "Covered"]
    gaps.sort(key=lambda r: (PRIORITIES.index(r["Priority"]), STATUSES.index(r["Status"]), r["ID"]))
    return gaps[:limit]


def summary(rows):
    return {s: sum(r["Status"] == s for r in rows) for s in ["Covered", "Partial", "Missing"]}


def report_markdown(profile, rows, reviewer):
    s = summary(rows)
    out = [f"# AI governance readiness report: {profile.get('company') or 'Unnamed'}", "",
           "Prototype first-pass check. Not an audit or certification.", "",
           f"Reviewed by: {reviewer}", "",
           f"AI system: {profile.get('use_case','')}", "",
           f"Data flow: {profile.get('data_flow','')}", "",
           f"Covered {s['Covered']}, Partial {s['Partial']}, Missing {s['Missing']} (of {len(rows)})", "",
           "## Fix first", ""]
    out += [f"{i}. [{r['Priority']}] {r['Action']} ({r['ID']}, {r['Area']})"
            for i, r in enumerate(top_actions(rows), 1)] or ["No open gaps."]
    out += ["", "## All checks", "", "| ID | Area | Status | Priority | Why | Note |", "|---|---|---|---|---|---|"]
    clean = lambda v: str(v or "").replace("|", "/").replace("\n", " ")
    out += ["| " + " | ".join(clean(r.get(k)) for k in ["ID", "Area", "Status", "Priority", "Why", "Consultant note"]) + " |"
            for r in rows]
    return "\n".join(out) + "\n"
