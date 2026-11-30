from mailroom.checks import check_subject


def make_issue(subject_line):
    return f"{subject_line}\n\nBody text\n"


def test_subject_normal_has_no_problems():
    assert check_subject(make_issue("Subject: Fresh tea picks for this week")) == []


def test_subject_exactly_50_has_no_problems():
    assert check_subject(make_issue("Subject: " + "A" * 50)) == []


def test_subject_51_has_one_problem():
    assert len(check_subject(make_issue("Subject: " + "A" * 51))) == 1


def test_empty_subject_has_one_problem():
    assert len(check_subject(make_issue("Subject:"))) == 1


def test_spaces_only_subject_has_one_problem():
    assert len(check_subject(make_issue("Subject:     "))) == 1


def test_missing_subject_has_one_problem():
    assert len(check_subject("Hello, welcome to our newsletter!\n\nBody text\n")) == 1


def test_subject_with_leading_spaces_has_one_problem():
    assert len(check_subject(make_issue("    Subject: Fresh tea picks"))) == 1


def test_subject_with_spaces_after_colon_has_no_problems():
    assert check_subject(make_issue("Subject:    Fresh tea picks")) == []


def test_emoji_subject_length_uses_python_len():
    subject = "👍🏽 Thanks for joining"
    assert len(subject) == 21
    assert check_subject(make_issue(f"Subject: {subject}")) == []
