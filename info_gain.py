"""Reference implementation: entropy and information gain on the Play-Tennis data.
Run:  python3 info_gain.py            (prints every step)
"""
from math import log2
from collections import Counter

DATA = [  # Outlook, Temperature, Humidity, Wind, Play
    ("Sunny","Hot","High","Weak","No"), ("Sunny","Hot","High","Strong","No"),
    ("Overcast","Hot","High","Weak","Yes"), ("Rain","Mild","High","Weak","Yes"),
    ("Rain","Cool","Normal","Weak","Yes"), ("Rain","Cool","Normal","Strong","No"),
    ("Overcast","Cool","Normal","Strong","Yes"), ("Sunny","Mild","High","Weak","No"),
    ("Sunny","Cool","Normal","Weak","Yes"), ("Rain","Mild","Normal","Weak","Yes"),
    ("Sunny","Mild","Normal","Strong","Yes"), ("Overcast","Mild","High","Strong","Yes"),
    ("Overcast","Hot","Normal","Weak","Yes"), ("Rain","Mild","High","Strong","No"),
]
ATTRS = ["Outlook", "Temperature", "Humidity", "Wind"]

def entropy(labels):
    n = len(labels)
    return max(0.0, -sum(c / n * log2(c / n) for c in Counter(labels).values() if c))

def information_gain(rows, a):
    labels = [r[-1] for r in rows]
    total = entropy(labels)
    rem = 0.0
    for v in sorted({r[a] for r in rows}):
        sub = [r[-1] for r in rows if r[a] == v]
        rem += len(sub) / len(rows) * entropy(sub)
    return total, rem, total - rem

if __name__ == "__main__":
    labels = [r[-1] for r in DATA]
    print(f"H(S) = {entropy(labels):.4f}  {dict(Counter(labels))}")
    for i, name in enumerate(ATTRS):
        print(f"\nAttribute {name}")
        for v in sorted({r[i] for r in DATA}):
            sub = [r[-1] for r in DATA if r[i] == v]
            print(f"  {v:9s} {dict(Counter(sub))}  H = {entropy(sub):.4f}")
        h, rem, g = information_gain(DATA, i)
        print(f"  Remainder = {rem:.4f}   Gain = {g:.4f}")
