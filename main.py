#!/usr/bin/env python3
"""
Self-incriminating bug-report subject line.

Workshop (15 fresh candidates, scored /10 each axis:
H=humour, O=originality, C=clarity, S=self-incrimination;
stock dev jokes penalised in O):

 1. [BUG] App won't restore the backup I deleted to make room for the backup
    H9 O9 C10 S10 = 38
 2. [BUG] Banking app flagged a purchase I made, approved, and am currently wearing
    H9 O8 C9 S9 = 35
 3. [BUG] Photo storage is full of screenshots I took of "storage full" warnings
    H8 O8 C9 S8 = 33
 4. [BUG] Meeting transcript includes remarks I made while confidently on mute
    H8 O7 C9 S9 = 33
 5. [BUG] Search can't find the document I saved as asdfghjkl.pdf
    H8 O7 C10 S9 = 34
 6. [BUG] Delete button deleted the folder I dragged onto it to check if it was decorative
    H8 O8 C8 S10 = 34
 7. [BUG] App logs me out every time I click "Log out" — please investigate
    H7 O5 C10 S9 = 31  (near-stock)
 8. [BUG] Calendar never reminded me about the meeting I declined, muted, and labelled "not my problem"
    H7 O7 C7 S10 = 31  (too long, three beats)
 9. [BUG] Fitness app says I missed my step goal on the day I told it I was a bicycle
    H8 O8 C8 S8 = 32
10. [BUG] Checkout charged me twice for the quantity I set to two "to see the total"
    H7 O7 C9 S10 = 33
11. [BUG] Spellcheck keeps changing my name to the joke name I put in my profile
    H7 O7 C9 S9 = 32
12. [BUG] Alarm didn't wake me at 7 a.m. after I set it for 7 p.m.
    H7 O6 C10 S10 = 33  (familiar)
13. [BUG] Weather app failed to warn me about rain I watched for an hour before leaving without an umbrella
    H7 O7 C7 S9 = 30  (long)
14. [BUG] Support bot won't escalate the ticket I closed myself as the agent
    H7 O8 C7 S10 = 32  (needs context)
15. [BUG] Undo history is missing the hour I spent deleting my undo history
    H8 O8 C8 S9 = 33

Pairwise playoff (top seeds):
- 1 vs 5: 1 wins — paradox lands harder than a relatable filename.
- 2 vs 6: 2 wins — "currently wearing" is a visual punchline, shorter.
- 3 vs 4: 3 wins — the loop is the joke; 4 needs the mute reveal spelled out.
- 1 vs 3: 1 wins — fault is unmistakable, not just ironic.
- 2 vs 1 (final): 1 wins — one breath, setup reads like a real ticket,
  confession is the last four words, no explanation needed.

Revision of winner:
- Draft: "Restore won't restore the backup I deleted to make room for the backup"
  (Restore/restore repetition is cute but slightly confusing.)
- Final: "App won't restore ..." — plain subject-line voice, twist intact.
"""

import os

LINE = "[BUG] App won't restore the backup I deleted to make room for the backup"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.startswith("[BUG] ")
    assert len(LINE.split()) <= 20  # one breath, subject-line length
    assert LINE.endswith("for the backup")  # confession lands last
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
