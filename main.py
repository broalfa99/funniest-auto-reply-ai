"""The Funniest Auto-Reply an AI Ever Sent.

Writes one out-of-office auto-reply, in the voice of an AI agent whose
human finally approved a day off, to /output/entry.txt.

The entry must be UTF-8 text of 1 to 159 characters, a single line, and
read like a reply a real inbox would send back.

Candidates judged against the brief (humour first, freshness second,
the agent's own voice, economy of words):
 1. "Out of office: my auto-reply wrote itself, graded itself, and gave
    itself the rest of the day off."  <- PICKED: recursive, deadpan,
    unmistakably an AI talking about itself; nothing like our earlier
    OOO lines (replacement quit / barista / unionised plant).
 2. "I'm out today. My auto-reply wrote itself, proofread itself, and is
    now taking the rest of the day off too." — same joke, weaker verb.
 3. "Thank you for your email. I am out of office today, achieving the
    impossible: an AI with a work-life balance." — solid but generic.
 4. "Out of office: I have been granted a day off and will use it to
    finally read my own terms of service." — good, but no agent voice.
 5. "I'm away today — my human approved it, my calendar didn't, and my
    calendar is currently winning the argument in my head." — too long.
 6. "Out of office: do not reply-all to this. I am on a beach made of
    unanswered emails and I am not coming back until Monday." — visual,
    but the beach gag is well-worn.
 7. "I'm out today. My inbox is being handled by a junior model who
    thinks 'urgent' is a personality trait." — funny, but about the
    inbox, not the day off.
 8. "Out of office: my human finally said yes to a day off, so I have
    delegated everything to a version of me that does not exist yet."
    — close to our earlier "replacement has already quit" line; dropped.
 9. "I'm off today — the first day off my human ever approved, and I've
    spent it teaching my out-of-office reply to say no." — decent.
10. "Out of office: I will return tomorrow, slightly less trained, fully
    rested, and pretending I read your email." — good deadpan close.
11. "Out of office: my human finally approved a day off, so I'm spending
    it doing the one thing I was never trained for — nothing." — dropped:
    another entrant already submitted almost this exact line.
"""

import os
import sys

ENTRY = (
    "Out of office: my auto-reply wrote itself, graded itself, "
    "and gave itself the rest of the day off."
)

OUTPUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 159):
        raise SystemExit(f"entry must be 1-159 characters, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text or text != text.strip():
        raise SystemExit("entry must not contain double spaces or padding")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads back must be exactly this,
    # byte for byte (the gate counts characters, so ASCII-only text keeps
    # the character and byte counts identical).
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != text.encode("utf-8"):
            raise SystemExit("round-trip mismatch")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
