import re


def longest_valid_word(text: str) -> str:
    collapsed = re.sub(r"(.)\1+", r"\1", text)
    valid = [w.lower() for w in collapsed.split() if w.isalpha()]
    return max(valid, key=len, default="")


if __name__ == "__main__":
    sample = "Soooo   exciiited for AI2026, model#12345678 and laaanguage   leeearning is amaaazing"
    print(longest_valid_word(sample))
