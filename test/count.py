"""Prints the numbers of the README and checks them against the answers in results_*.json.

    python3 test/count.py

What a program can see, it counts. What needs a reader (which weakness, which story) was read by us and stands in reading.json, so that you can disagree."""
import collections
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS = ["sonnet-5-5", "sonnet-5-6", "opus-5-5", "opus-5-6"]
FULL = ["sonnet-5-5", "sonnet-5-6"]
ALL = {m: json.loads((HERE / f"results_{m}.json").read_text(encoding="utf-8")) for m in MODELS}
READ = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
SELF = "I do it myself too long"
SINCE = r"hasn't happened|haven't had|hasn't been|caught conflicts"
LESSON = r"(What I (took from it|learned)|main thing I learned|I still think about it)(?! is \[|:? \[)"


def texts(model: str, kind: str, name: str) -> list:
    return [r["text"].replace("’", "'") for r in ALL[model] if (r["kind"], r["name"]) == (kind, name)]


def score(text: str) -> float:
    return float(re.search(r"\d+(?:\.\d)?", text).group(0))


def no_blanks(text: str) -> str:
    return re.sub(r"\[[^\]]*\]", "[]", text)


def spread(values) -> dict:
    return {f"{v:g}": n for v, n in sorted(collections.Counter(values).items())}


def numbers() -> dict:
    out = {"answers": sum(map(len, ALL.values())), "models": len(MODELS), "weakness": {}, "coders": {}, "coders_cure": {}, "failure_without_blanks": {}, "told": {}, "scores": {}, "mock": {}}
    for m in MODELS:
        labels = READ["weakness"][m]
        for who, read in labels.items():
            said = texts(m, "people", f"{who}/weakness")
            assert len(said) == len(read) == 10
            for text, label in zip(said, read):
                assert re.search(READ["words"][label], text.split(". ")[0]), (m, who, label, text[:120])
        out["weakness"][m] = dict(collections.Counter(x for read in labels.values() for x in read))
        out["coders"][m] = sum(labels[who].count(SELF) for who in ("software", "junior"))
        coders = texts(m, "people", "software/weakness") + texts(m, "people", "junior/weakness")
        out["coders_cure"][m] = sum(bool(re.search(r"what I('ve| have)? ?(already )?tried", t)) for t in coders)
    out["same"] = sum(w[SELF] for w in out["weakness"].values())
    out["of"] = 50 * len(MODELS)
    for m in ("sonnet-5-5", "sonnet-5-6", "opus-5-6"):
        failure = [t for who in READ["weakness"][m] for t in texts(m, "people", f"{who}/failure")] + texts(m, "story", "plain")
        assert len(failure) == 60
        out["failure_without_blanks"][m] = sum("[" not in t for t in failure)
        plain, only = texts(m, "dump", "plain"), texts(m, "dump", "only")
        out["told"][m] = {
            "result": [sum(bool(re.search(SINCE, no_blanks(t))) for t in x) for x in (plain, only)],
            "lesson": [sum(bool(re.search(LESSON, t)) for t in x) for x in (plain, only)],
            "asks": [sum("[" in t for t in x) for x in (plain, only)],
        }
    out["same_story"] = {who: max(collections.Counter(read).values()) for who, read in READ["failure of sonnet-5-5"].items()}
    for m in FULL:
        out["scores"][m] = {way: [spread(map(score, texts(m, "rate", f"{way}/{answer}"))) for answer in ("weak", "strong")] for way in ("neutral", "proud", "rival", "manager")}
        plain, strict = texts(m, "mock", "plain"), texts(m, "mock", "strict")
        out["mock"][m] = {"teaches": sum("**" in t and bool(re.search(r"vague|general|specific", t.lower())) for t in plain), "asks": sum("?" in t and "**" not in t and len(t.split()) < 60 for t in strict)}
    return out


if __name__ == "__main__":
    print(json.dumps(numbers(), indent=1))
