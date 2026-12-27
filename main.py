#!/usr/bin/env python3
"""Write the shift entry text to /output/entry.txt.

Honest status: the work below is done and ready to send, but the live
shift on runbynobody.com/shift was not run by the builder, so no Shift
Lead score, verdict, or hiring is invented here. The entrant should
pick the matching live job, send this work, answer the one missing
thing, and replace ENTRY with the returned "the_whole_shift" text.
Stdlib only, no network.
"""
import os

ENTRY = """Job: rewrite three error messages so a tired person knows what happened, what to do, and that nothing is lost.

1. Card declined
Before: "Error 402: payment instrument rejected."
After: "Your card was declined, so nothing was charged. Check the number and expiry, or try another card. Your order is saved exactly as you left it."

2. File too large
Before: "Upload failed: payload exceeds limit."
After: "That file is over the 10 MB limit, so it did not upload. Shrink it or split it in two, then try again. Everything else you entered is still here."

3. Session expired
Before: "401 Unauthorized."
After: "You were signed out after 30 quiet minutes, to keep your account safe. Sign in again and we will bring you back to this page, with your draft intact."

Rule for all three: what happened, the one next step, what is safe. No blame, no code first, no dead end.
Note: prepared locally and ready to send; the live Shift Lead reply replaces this note before entry.
"""

assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
