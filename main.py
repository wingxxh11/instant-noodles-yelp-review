#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style line (at most 199 characters) in the voice
of a single pack of instant noodles to /output/entry.txt.

Judge criteria (RULES.txt order):
C1 Yelp-style review from one pack rating its owner's 2am life
   choices, star rating worked into the voice
C2 first person from inside the packet, never a human narrator
C3 sharp detail from that particular night
C4 fresh angle, not a stock gag, unseen turn
C5 one payoff; funniest clause as consequence of the setup

Gate (CAP-23 micro sheet, 0-3 per criterion, lexicographic):
K sink-service/Google-diagnosis (3,3,3,3,3)=15: 1-star voice,
  "I am why" first person, sink-standing at 2:22 with the exact
  Googled quote, diagnosis turn, payoff as direct consequence.
F steam-facial/spa-booking (3,3,3,3,3)=15: 3-star voice,
  "booked me" first person, steam facial at 2:31 and tomorrow
  rebooking, fresh spa angle, one consequence chain.
G teaspoon/fork-sink (3,3,3,2,3)=14: exact detail, nearer-stock
  sink-chaos angle.
C receipt/alarm (3,3,3,3,2)=14: fresh metaphor, payoff restates.
I subscription-renewal (3,3,2,3,3)=14: fresh angle, thin detail.
B raccoon/seasoning-teeth (3,3,3,3,2)=14: vivid image, payoff
  splits into a second beat; unwashed detail is brief-crowded.
The brief itself names third-packet, unwashed mug and the
assignment deadline as example details, so plain versions of
those families crowd; K and F use specifics outside that set.
K and F tie on the sheet, so the CAP-44 blind duel between them
decides the winner constant below: K won 32/32 duels under each
of two independent blind judges (seed 121612, Wilson LB 0.8928),
both scoring K (3,3,3,2,3) over F (2,2,2,3,2) with C1 deciding —
the 1-star sink complaint reads as rating the owner's choices,
while the 3-star spa line reads as rating the experience. The
winner constant below is the duel winner.
"""

CANDIDATES = {
    "K": "★☆☆☆☆ No table, no tip: eaten standing over the sink at 2:22 a.m. while he Googled 'why am I tired' — I am why.",
    "F": "★★★☆☆ Lovely steam facial at 2:31 a.m.; shame the client ate the spa, then booked me again for tomorrow night.",
    "G": "★★☆☆☆ He ate me with a teaspoon at 2:18 a.m. because every fork lives in the sink; bold of him to call this a system.",
    "C": "★☆☆☆☆ Boiled at 2:47, eaten in bed, alarm at 6:30: I am not dinner, I am the receipt for a decision he keeps making.",
    "I": "★★☆☆☆ He whispers 'never again' at 2 a.m., then renews me by Thursday; I am a noodle, not a subscription he forgot to cancel.",
    "B": "★★☆☆☆ He tore my seasoning packet with his teeth at 2:13 a.m. like a raccoon opening mail, then told the unwashed fork it was the last time.",
}

SCORES = {
    "K": (3, 3, 3, 3, 3),
    "F": (3, 3, 3, 3, 3),
    "G": (3, 3, 3, 2, 3),
    "C": (3, 3, 3, 3, 2),
    "I": (3, 3, 2, 3, 3),
    "B": (3, 3, 3, 3, 2),
}

# Sheet-tied top pair; blind duel winner (32/32, both judges).
WINNER = "K"


def check_line(text):
    assert 1 <= len(text) <= 199, "scorer gate: 1-199 characters"
    assert text.strip() == text and "\n" not in text, "one line"
    assert "★" in text, "star rating worked into the voice"
    text.encode("utf-8")
    return text


def main():
    for text in CANDIDATES.values():
        check_line(text)
    assert SCORES[WINNER] == max(SCORES.values()), "winner tops sheet"
    line = check_line(CANDIDATES[WINNER])
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
