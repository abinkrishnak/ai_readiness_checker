"""Writes three made-up companies. All names and facts are fictional."""
import json
from questions import QUESTIONS

def build(profile, yes_with_evidence=(), yes_no_evidence=(), partly=()):
    answers = {}
    for qid, _a, _r, _c, _q, expected, _f in QUESTIONS:
        n = int(qid[1:])
        if n in yes_with_evidence: answers[qid] = {"answer": "Yes", "evidence": f"{expected} (dummy)"}
        elif n in yes_no_evidence: answers[qid] = {"answer": "Yes", "evidence": ""}
        elif n in partly: answers[qid] = {"answer": "Partly", "evidence": ""}
        else: answers[qid] = {"answer": "No", "evidence": ""}
    return {"profile": profile, "answers": answers}

SAMPLES = {
 "weak_clinic": build(dict(company="Demo Clinic (fictional)", industry="Healthcare", countries="Singapore",
    use_case="AI assistant that suggests and books outpatient slots",
    data_flow="Referral form -> clinic database -> hosted LLM API -> booking system",
    personal_data=True, sensitive_data=True, affects_people=True),
    yes_with_evidence=(9, 16), yes_no_evidence=(10,), partly=(2, 12)),
 "medium_retail": build(dict(company="Demo Retail (fictional)", industry="Retail", countries="Singapore, India",
    use_case="Support assistant that drafts replies for staff",
    data_flow="Support ticket -> policy search -> hosted LLM API -> staff review",
    personal_data=True, sensitive_data=False, affects_people=True),
    yes_with_evidence=(1, 2, 7, 9, 10, 16, 17), yes_no_evidence=(4, 14), partly=(5, 11, 12, 15, 18)),
 "strong_logistics": build(dict(company="Demo Logistics (fictional)", industry="Logistics", countries="Singapore",
    use_case="Forecasts daily parcel volume for planning",
    data_flow="Shipment counts -> in-house model -> planning dashboard",
    personal_data=False, sensitive_data=False, affects_people=False),
    yes_with_evidence=tuple(range(1, 19)), partly=(19, 20)),
}
if __name__ == "__main__":
    for name, data in SAMPLES.items():
        with open(f"samples/{name}.json", "w") as f:
            json.dump(data, f, indent=2)
