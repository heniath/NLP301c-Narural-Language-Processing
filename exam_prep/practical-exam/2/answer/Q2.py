import re


def extract_title_phrases(text: str) -> list:
    phrases = re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)
    return list(dict.fromkeys(phrases))


if __name__ == "__main__":
    sample = (
        "Alice is a Data Scientist in New York. Her friend is an AI Engineer "
        "studying Machine Learning with another Data Scientist in San Francisco."
    )
    print(extract_title_phrases(sample))
