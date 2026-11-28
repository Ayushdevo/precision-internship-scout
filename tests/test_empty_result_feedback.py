from streamlit.testing.v1 import AppTest


def test_empty_search_does_not_invite_review_of_nonexistent_matches():
    app = AppTest.from_file("../app.py").run()
    app.text_input(key="search_keyword").set_value("unobtainium").run()
    app.button(key="btn_deploy_scout").click().run()
    assert not app.exception
    assert any("No sample listings match" in item.value for item in app.info)
    assert not any("Review the illustrative matches" in item.value for item in app.success)


def test_nonempty_search_shows_result_review_message():
    app = AppTest.from_file("../app.py").run()
    app.button(key="btn_deploy_scout").click().run()
    assert not app.exception
    assert any("Review the illustrative matches" in item.value for item in app.success)
