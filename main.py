"""
The Bouncer Waved Me In - a mosquito explains the CPAP mask incident.

Most people picture the three a.m. mosquito as a tiny burglar
hovering over an exposed ankle, plotting a getaway through the
dark. This one took a stranger route. It found the one address
in the bedroom that was supposed to be sealed, pressurised and
guarded, and it treated that seal like a velvet rope at a club.

A CPAP mask is meant to be a fortress. Straps cinch it down,
the cushion hugs the face, and a steady stream of air keeps
the whole arrangement humming through the night. To a mosquito
with any sense, that humming should read as a warning sign.
To this mosquito, it read as bass leaking out of a venue door.

That is where the bouncer joke earns its keep. The mask is
not described as broken, faulty or badly fitted, because a
broken mask would make the sleeper the careless one. Instead
the mosquito compliments the security as if the guard had
personally checked its name, nodded, and stepped aside. The
smugness lands harder when the intruder pretends it was on
the guest list all along rather than squeezing past a seal.

The time is deliberately not a round three o'clock. Eleven
minutes past suggests the mosquito had been casing the room,
waiting for the breathing to settle into that deep, rhythmic
pattern that says the host is finally, fully asleep. Precision
makes the alibi feel confessed rather than invented, like a
timestamp read off a door camera by someone proud of it.

Inside the mask is the room detail, and it does double duty.
It is literally a place in the bedroom, the small pressurised
cave strapped to the sleeper's face, and it is also the most
absurd place a bite could be staged. Ears and ankles are
expected. The warm, damp, wind-blown interior of a medical
device is a location no template line would bother to claim.

The nose is the only sensible target once inside. Cheeks
press against the cushion, lips are busy with the airflow,
but the nose sits right there in the middle of the weather
system, unguarded and faintly ridiculous. A bite there also
explains the morning mystery: an itch exactly where the mask
was supposed to make itching impossible, discovered only when
the straps come off and the evidence is finally visible.

Voice matters as much as the setup. The mosquito is not
apologising, fleeing or begging for mercy. It is reviewing
the venue. Nice bouncer, he waved me in - that is a patron
leaving a five-star comment about the door staff, and the
casual praise is what makes the violation feel so cheeky.
The sleeper spent money on equipment, a prescription and a
good night's sleep, and the mosquito still got table service.

There is also a quiet reversal of power in the image. The
machine exists because the sleeper needs help breathing, so
the mask marks them as vulnerable in a very specific, modern,
slightly comic way. The mosquito exploits exactly that
vulnerability and then has the nerve to thank the staff. It
turns a medical routine into a nightclub anecdote, which is
why the line belongs to this sleeper and this night alone.

Keeping the whole thing to one breath matters too. No setup
about the bedroom, no explanation of what CPAP stands for,
no second sentence softening the punch. The colon does the
scene change, the dash does the shrug, and the bouncer line
closes the door behind the mosquito as it leaves. Eighty
characters is plenty when every detail is pulling weight:
the odd minute, the sealed mask, the nose, and the guard who
somehow decided this guest looked like he belonged inside.
"""

import os


def main():
    # One line only: the gate caps the entry at a hundred characters,
    # and this confession about the bouncer needs no second sentence.
    line = "3:11 a.m. inside your CPAP mask: I bit your nose — nice bouncer, he waved me in."
    assert 1 <= len(line) <= 100
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
