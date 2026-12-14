from engine import assess, priority_for, status_for, summary, top_actions, report_markdown
from make_samples import SAMPLES


def run(name):
    return assess(SAMPLES[name]["profile"], SAMPLES[name]["answers"])


def test_yes_needs_evidence():
    assert status_for("Yes", "") == "Partial"
    assert status_for("Yes", "  ") == "Partial"
    assert status_for("Yes", "log") == "Covered"


def test_priority():
    assert priority_for("Missing", True, False) == "High"
    assert priority_for("Partial", True, False) == "Medium"
    assert priority_for("Partial", True, True) == "High"
    assert priority_for("Partial", False, False) == "Low"
    assert priority_for("Covered", True, True) == "-"


def test_blank_is_all_missing():
    assert summary(assess({}, {}))["Missing"] == 20


def test_sample_counts():
    assert summary(run("weak_clinic")) == {"Covered": 2, "Partial": 3, "Missing": 15}
    assert summary(run("medium_retail")) == {"Covered": 7, "Partial": 7, "Missing": 6}
    assert summary(run("strong_logistics")) == {"Covered": 18, "Partial": 2, "Missing": 0}


def test_top_actions_and_report():
    rows = run("weak_clinic")
    assert len(top_actions(rows)) == 5 and all(r["Priority"] == "High" for r in top_actions(rows))
    assert "Not an audit" in report_markdown(SAMPLES["weak_clinic"]["profile"], rows, "Tester")
