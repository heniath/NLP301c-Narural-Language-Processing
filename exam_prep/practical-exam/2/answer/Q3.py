import re
from collections import Counter


def count_email_domains(text: str) -> list:
    emails = re.findall(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b", text)
    unique_emails = {e.lower() for e in emails}
    domains = [e.split("@")[1] for e in unique_emails]
    counts = Counter(domains)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    sample = (
        "Contact alice@gmail.com, BOB@fpt.edu.vn, charlie@gmail.com, "
        "ALICE@gmail.com, dave@yahoo.com, and eve@fpt.edu.vn. "
        "Ignore invalid@ and @nope.com."
    )
    print(count_email_domains(sample))
