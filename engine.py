import math, re, statistics
from collections import Counter

def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())

def analyze(x):
    rows = []
    def emit(label, score, evidence):
        if not math.isfinite(score) or not 0 <= score <= 100:
            raise ValueError("Invalid score")
        rows.append(dict(label=str(label), score=round(score, 2), evidence=evidence))

    for k,(wins,n) in x["arms"].items():
        if not 0<=wins<=n or n<=0:
            raise ValueError("Enter successes and total trials")
        p=wins/n
        z=1.96
        mid=(p+z*z/(2*n))/(1+z*z/n)
        radius=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
        emit(k,max(0,100*(mid-radius)),f"{wins}/{n} · observed {p:.1%} · interval {mid-radius:.1%} to {mid+radius:.1%}")

    if not rows:
        raise ValueError("Supply at least one record")
    return sorted(rows, key=lambda r: -r["score"])
