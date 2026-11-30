class Issue:
    def __init__(self, subject: str, preview: str, body: str, text: str):
        self.subject = subject
        self.preview = preview
        self.body = body
        self.text = text

    @property
    def links(self) -> list[str]:
        found = []
        for line in self.body.splitlines():
            if "](https://" in line or "](http://" in line:
                start = line.index("](") + 2
                end = line.index(")", start)
                found.append(line[start:end])
        return found

    def personalize(self, first_name: str) -> str:
        return self.body.replace("{{first_name}}", first_name)


def read_issue(path: str) -> Issue:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    subject = ""
    preview = ""
    body_lines = []
    for line in text.splitlines():
        if line.startswith("Subject:") and not subject:
            subject = line[len("Subject:"):].strip()
        elif line.startswith("Preview:") and not preview:
            preview = line[len("Preview:"):].strip()
        else:
            body_lines.append(line)
    return Issue(subject, preview, "\n".join(body_lines), text)
