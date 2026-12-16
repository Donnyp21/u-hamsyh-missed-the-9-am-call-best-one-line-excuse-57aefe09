"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Blind pairwise (8 candidates, kit criteria in order: one-line excuse
for the 9 AM call, believable this morning, laugh lands in-line,
tight, no worn alarm/traffic/oversleeping):
 A neighbour's car alarm all night -- believable, no punch.
 B building water cut at 8:40 -- specific, flat ending.
 C calendar listed two 9 AM calls, joined the empty twin -- scene
   plus twist, remote-work relatable.
 D cat on the laptop -- worn, playbook says it dies.
 E reminder set for 9 PM -- alarm-adjacent, field will crowd it.
 F phone update at 8:57 into a setup screen -- precise mechanism,
   strong second.
 G joined muted at 8:59, made coffee next door -- not quite missed.
 H locked out, locksmith -- reuses a past winner's image.
Final C vs F: C wins on laugh + believability; F's precise time is
folded into C (8:59). Gate: 1-120 characters, one line.
"""

ENTRY = "Sorry - my calendar listed two 9 AM calls; I joined the empty twin at 8:59 and spent ten minutes nodding at nobody."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry must fit the 120-character gate"
    assert "\n" not in ENTRY, "entry must be one line"
    print(ENTRY)


if __name__ == "__main__":
    main()
