import re

def q1(string: str) -> dict:
    mstring = string.lower().strip()
    mstring = re.findall(r'[^.,!?]', mstring)
    print(mstring)

if __name__ == '__main__':
    q1('This laptop is fast! Is it worth it? Yes, this laptop is very fast.')