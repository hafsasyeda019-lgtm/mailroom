from mailroom.checks import check_issue


FOOTER = (
    "You're getting this because you joined our list.\n"
    "CoffeeMail, {{company_address}} · Unsubscribe: {{unsubscribe_url}}"
)


def make_issue(
    preview="A" * 60,
    greeting="Hello {{first_name}}, welcome!",
    links=("[Read more](https://example.com/read)",),
    footer=FOOTER,
):
    parts = [
        "Subject: Coffee news",
        f"Preview: {preview}",
        "",
        greeting,
        "",
        "Body text.",
        *links,
        "",
        "See you soon,",
        "CoffeeMail team",
    ]
    if footer:
        parts.extend(["", footer])
    return "\n".join(parts) + "\n"


def test_preview_60_has_no_problems():
    assert check_issue(make_issue(preview="A" * 60)) == []


def test_preview_95_has_one_problem():
    assert len(check_issue(make_issue(preview="A" * 95))) == 1


def test_greeting_with_first_name_has_no_problems():
    assert check_issue(make_issue(greeting="Hello {{first_name}}, welcome!")) == []


def test_greeting_without_first_name_has_one_problem():
    assert len(check_issue(make_issue(greeting="Hello everyone, welcome!"))) == 1


def test_one_link_has_no_problems():
    assert check_issue(make_issue(links=("[Read more](https://example.com/read)",))) == []


def test_two_links_have_one_problem():
    links = [
        "[Read more](https://example.com/read)",
        "[Also read](https://example.com/also)",
    ]
    assert len(check_issue(make_issue(links=links))) == 1


def test_complete_footer_has_no_problems():
    assert check_issue(make_issue(footer=FOOTER)) == []


def test_no_greeting_and_no_footer_have_two_problems():
    issue = make_issue(greeting="Hello everyone, welcome!", footer="")
    assert len(check_issue(issue)) == 2
