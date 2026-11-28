from scoring import compute_dynamic_match


def test_multiword_requirement_matches_tabs_newlines_and_repeated_spaces():
    score, matched, missing = compute_dynamic_match(
        ["Vector Databases", "API design"], "Vector\t\nDatabases, API   design"
    )
    assert (score, matched, missing) == (100, ["Vector Databases", "API design"], [])


def test_multiword_requirement_still_respects_token_boundaries():
    score, matched, missing = compute_dynamic_match(
        ["Vector Databases"], "PreVector DatabasesExtra"
    )
    assert (score, matched, missing) == (0, [], ["Vector Databases"])
