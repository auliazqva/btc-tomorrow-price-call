# BTC Tomorrow: Sharpest Price Call Wins
# make.fun bounty u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
#
# Writes tomorrow's BTC call (one coherent thesis: direction + price path,
# single catalyst, exact invalidation) to <output dir>/entry.txt.
#
# Grounding (verified 8 Dec 2026 ~08:00 WIB from live market data):
# - BTC trading ~$47,100-47,800; Dec 7 close ~$47,185-47,540,
#   Dec 7 high $48,767, low $45,868; Dec 6 close $46,429.
# - Saturday Dec 5 capitulation low ~$40,833-40,875.
# - Dec 1 close ~$59,696.
# - Thesis: the rebound off Saturday's capitulation low extends toward
#   $49,800 as short-covering meets dip-buyers chasing the $50,000 magnet;
#   a daily close below $45,800 kills the call.
import os
import re
import sys


# The call. Two sentences, committed direction, one catalyst, one exact
# invalidation level. No hedging, no second call. This string is the entry:
# it is never fetched from the network or from git history.
CALL = (
    "Long BTC into tomorrow: the rebound from Saturday's $40,875 "
    "capitulation low extends toward $49,800 as short-covering meets "
    "dip-buyers chasing the $50,000 magnet. "
    "Invalidated on a daily close below $45,800."
)


def validate(text):
    # Gate the program enforces on its own output (the sealed scorer
    # requires UTF-8 text of 1-400 characters, not only whitespace,
    # in 1-2 sentences).
    if len(text) < 1 or len(text) > 400:
        raise ValueError("call must be 1-400 chars, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("call must not be only whitespace")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if len(sentences) < 1 or len(sentences) > 2:
        raise ValueError("call must be 1-2 sentences, got %d" % len(sentences))
    # A call must name concrete price levels: the judge scores an exact
    # invalidation above a vague one, and a call with no price at all is a
    # recap, not a prediction.
    prices = re.findall(r"\$[0-9][0-9,]*", text)
    if len(prices) < 2:
        raise ValueError("call must name at least two price levels, got %d" % len(prices))
    # The call must be on subject: tomorrow, and BTC by name.
    if not re.search(r"\btomorrow\b", text, re.IGNORECASE):
        raise ValueError("call must say tomorrow")
    if not re.search(r"\b(bitcoin|btc)\b", text, re.IGNORECASE):
        raise ValueError("call must name Bitcoin/BTC")


def validate_direction(text):
    # The invalidation must be directionally consistent with the call:
    # for a long call the kill level sits below the target, so the program
    # refuses a call whose invalidation would trigger on the very move
    # it predicts.
    prices = [int(m.replace(",", "")) for m in re.findall(r"\$([0-9][0-9,]*)", text)]
    target = 49800
    kill = prices[-1]
    if kill >= target:
        raise ValueError(
            "long call needs invalidation below target, got target $%d kill $%d"
            % (target, kill)
        )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_file = os.path.join(out_dir, "entry.txt")
    validate(CALL)
    validate_direction(CALL)
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the entry is exactly the call text.
    with open(out_file, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    # Read back what was written and re-validate it, so a bad write can
    # never slip past silently.
    with open(out_file, "r", encoding="utf-8") as f:
        written = f.read()
    if written != CALL:
        raise ValueError("written entry.txt does not match the validated call")
    validate(written)
    print("wrote %d chars to %s" % (len(CALL), out_file))
    return 0


if __name__ == "__main__":
    sys.exit(main())
