"""A new candidate session must not claim skills without user evidence."""
from streamlit.testing.v1 import AppTest


def test_new_session_has_no_prefilled_skill_evidence():
    app = AppTest.from_file("../app.py").run()
    assert not app.exception
    assert app.text_area(key="vault_candidate_skills").value == ""
    app.button(key="btn_deploy_scout").click().run()
    assert not app.exception
    assert any("0% keyword coverage" in item.value for item in app.markdown)
