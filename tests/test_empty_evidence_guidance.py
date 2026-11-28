from streamlit.testing.v1 import AppTest


def test_blank_profile_gets_actionable_coverage_guidance():
    app = AppTest.from_file("../app.py").run()
    assert not app.exception
    assert any("Add your skills or upload a resume" in item.value for item in app.info)


def test_entered_skills_remove_empty_evidence_guidance():
    app = AppTest.from_file("../app.py").run()
    app.text_area(key="vault_candidate_skills").set_value("Python").run()
    assert not app.exception
    assert not any("Add your skills or upload a resume" in item.value for item in app.info)
