import re


def extract_hashtags(text: str) -> list:
    tags = [t.lower() for t in re.findall(r"#([A-Za-z][A-Za-z0-9]*)\b", text)]
    return list(dict.fromkeys(tags))


if __name__ == "__main__":
    sample = "Loving #Python3 and #NLP! Check out #python3 tips for #2026 and #AI."
    print(extract_hashtags(sample))
