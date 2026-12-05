import re


def has_repeated_sentence(text: str) -> bool:
    sentences = []
    for part in re.split(r"[.!?]+", text):
        norm = " ".join(part.lower().replace(",", "").split())
        if norm:
            sentences.append(norm)
    return len(sentences) != len(set(sentences))


if __name__ == "__main__":
    s1 = "Hello, how are you? I am fine!   hello   how are you?"
    s2 = "AI is changing the world. NLP is a branch of AI!"
    print(has_repeated_sentence(s1))
    print(has_repeated_sentence(s2))
