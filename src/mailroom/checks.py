def check_subject(issue_text: str) -> list[str]:
    problems = []
    subject = None
    subject_line = 1
    for number, line in enumerate(issue_text.splitlines(), start=1):
        if line.startswith("Subject:"):
            subject = line[len("Subject:"):].strip()
            subject_line = number
            break
    if subject is None:
        problems.append(f"subject is missing (line {subject_line})")
    elif subject == "":
        problems.append(f"subject is empty (line {subject_line})")
    elif len(subject) > 50:
        problems.append(f"subject is too long (line {subject_line})")
    return problems


def check_issue(issue_text: str) -> list[str]:
    problems = []
    problems.extend(check_subject(issue_text))
    numbered_lines = list(enumerate(issue_text.splitlines(), start=1))
    lines = [line.strip() for line in issue_text.strip().splitlines()]

    preview = None
    preview_line = 1
    for number, line in numbered_lines:
        if line.startswith("Preview:"):
            preview = line[len("Preview:"):].strip()
            preview_line = number
            break
    if preview is None:
        problems.append(f"preview is missing (line {preview_line})")
    elif len(preview) > 90:
        problems.append(f"preview is too long (line {preview_line})")

    if "{{first_name}}" not in issue_text:
        problems.append("greeting is missing (line 1)")

    link_lines = [
        number
        for number, line in numbered_lines
        if "](https://" in line or "](http://" in line
    ]
    if len(link_lines) != 1:
        link_line = link_lines[0] if link_lines else 1
        problems.append(f"issue needs exactly one link (line {link_line})")

    if not (
        len(lines) >= 2
        and lines[-2].startswith("You're getting this because")
        and "Unsubscribe: {{unsubscribe_url}}" in lines[-1]
    ):
        problems.append(f"footer is missing (line {len(numbered_lines)})")
    return problems
