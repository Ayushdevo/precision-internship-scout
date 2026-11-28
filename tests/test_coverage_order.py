from streamlit.testing.v1 import AppTest


def test_results_rank_by_evidence_and_reorder_when_profile_changes():
    app = AppTest.from_file("../app.py").run()
    app.text_input(key="search_keyword").set_value("").run()
    app.text_area(key="vault_candidate_skills").set_value("Docker").run()
    app.button(key="btn_deploy_scout").click().run()
    assert not app.exception
    cards = [x.value for x in app.markdown if '<div class="job-card">' in x.value]
    assert len(cards) == 3
    assert "TechScale AI" in cards[0]

    app.text_area(key="vault_candidate_skills").set_value("Stochastic calculus").run()
    assert not app.exception
    cards = [x.value for x in app.markdown if '<div class="job-card">' in x.value]
    assert "QuantLabs" in cards[0]
