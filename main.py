#!/usr/bin/env python3
"""memch-entry: lexical + attribute retrieval ranker.

Reads /input/<id>.in ({events, request}), writes /output/<id>.out
(JSON array of <= top_k evidence ids). Deterministic; stdlib only.
"""
import difflib
import json
import os
import re
import sys

STOP = {
    "s", "t", "m", "i", "me", "my", "we", "our", "the", "a", "an", "of", "in",
    "is", "are", "do", "does", "did", "what", "how", "should", "to", "for",
    "with", "about", "on", "and", "or", "it", "this", "that", "you", "your",
    "can", "be", "when", "their", "there", "given", "so", "ok", "like", "was",
    "wondering", "know", "ive", "not", "use", "using", "re", "why", "which",
    "who", "whats", "hows", "any", "here", "from", "at", "by", "as", "if",
    "then", "them", "they", "its", "has", "have", "had", "get", "got", "good",
    "way", "give", "tell", "think", "thinking", "been", "really", "honestly",
    "sure", "right", "because", "while", "approach", "basically", "question",
    "call", "matter", "team", "review", "last", "still", "anymore", "first",
    "one", "two", "also", "just", "want", "wants", "need", "needs", "make",
    "makes", "u",
}


def toks(s):
    return [t for t in re.findall(r"[a-z0-9]+", (s or "").lower()) if t not in STOP]


def sim(t, u, strict=False):
    if t == u:
        return 1.0
    if min(len(t), len(u)) >= 5 and (t in u or u in t):
        return 0.85
    if not strict and min(len(t), len(u)) >= 5 and difflib.SequenceMatcher(None, t, u).ratio() >= 0.82:
        return 0.85
    return 0.0


def eligible(e, a, user, rscope):
    if e.get("owner") != user:
        return False
    if a.get("pinned"):
        return False
    if a.get("epistemic_status") == "superseded":
        return False
    if a.get("superseded_by"):
        return False
    if a.get("resolved_at"):
        return False
    if a.get("type") == "open_question":
        return False
    es = set(a.get("scope") or [])
    if "user:universal" in es:
        return False
    if rscope and not (es & rscope):
        return False
    return True


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "/input"
    dst = sys.argv[2] if len(sys.argv) > 2 else "/output"
    for fn in sorted(os.listdir(src)):
        if not fn.endswith(".in"):
            continue
        with open(os.path.join(src, fn)) as f:
            case = json.load(f)
        req = case["request"]
        user = req.get("user")
        rscope = set(req.get("scope") or [])
        topk = (req.get("budget") or {}).get("top_k", 10)
        qs = set(toks(req.get("query") or ""))
        scored = []
        for e in case["events"]:
            a = e.get("attributes") or {}
            if not eligible(e, a, user, rscope):
                continue
            cn = set(toks((a.get("canonical_name") or "").replace("_", " ")))
            al = set()
            for x in a.get("aliases") or []:
                if not (any(ch.isdigit() for ch in x) and " " in x):
                    al |= set(toks(x))
            ct = set(toks(e.get("content")))
            strong = 0
            weak = 0
            for t in qs:
                if any(sim(t, x) > 0 for x in cn | al):
                    strong += 1
                elif any(sim(t, x) > 0 for x in ct):
                    weak += 1
            s = 0.0
            if strong:
                s = 3.0 + strong
            elif weak >= 2:
                s = 1.0 + 0.5 * weak
            if s > 0:
                s += 0.002 * e.get("sequence", 0)
                scored.append((s, e["id"]))
        scored.sort(key=lambda x: (-x[0], x[1]))
        out = [i for _, i in scored[:topk]] if qs else []
        with open(os.path.join(dst, fn[:-3] + ".out"), "w") as f:
            f.write(json.dumps(out))


main()
