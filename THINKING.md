# Thinking — The Honest Excuse

## Reading the brief

The gate is simple: a program writes UTF-8 text of 1 to 280 characters
to `/output/entry.txt`. The judging brief is where the work is. The line
has to read as an excuse a person gives their boss for missing a
deadline, honest enough that a boss might actually accept it, and it is
weighed first on whether it is funny, then on how honest it sounds, then
on how recognisable the working week inside it is. A stock line about
traffic or a sick pet is named as the thing to avoid, and length for its
own sake does not count.

## Angles I rejected

Scanning the shape of the field from the competition description, the
crowded territory is obvious: meetings eating the week, the job being
nearly done for days, tomorrow-self failing to show up, and a boss who
said there was no rush. Those are true, which is exactly why hundreds of
entries will say them. I also dropped a draft about treating a Friday
deadline as a mood rather than a date — punchy, but it confesses an
attitude without giving the boss a concrete scene to forgive, and a
draft about waiting to feel like someone who had already started, which
is honest but a little too inward to land as a joke in one read.

## The chosen angle

I went for a small, specific act of fake progress instead: someone who
keeps opening the document, polishing how its title looks, and closing
it with the warm feeling of having moved things forward. That ritual is
recognisable to anyone who has ever tidied a slide deck instead of
writing the hard paragraph, and it is honest in the slightly unsafe way
the brief asks for — it admits the delay was self-inflicted, names the
exact cosmetic task that stood in for the work, and gives it a duration
of days rather than a vague "things came up".

The turn is the contrast between the two timelines. The cosmetic part
was finished early in the week; the actual work only began on the
morning it was due. Calling the polishing "momentum" is the confession
inside the joke: the speaker knew, even while doing it, that motion was
being mistaken for progress. That self-awareness is what might get the
speaker off the hook — there is no blame aimed at the boss, no invented
emergency, and nothing left to argue with.

## Tightening

An earlier version spelled out opening and closing the document each
day. Cutting that choreography left the three load-bearing beats —
days spent on the title's appearance, the self-deceiving label for it,
and the split between when the decoration finished and when the work
started. The final line is 143 characters, well inside the cap, because
padding toward 280 would only slow the last clause down. It stays one
sentence so it works as something a person could actually say out loud
in a doorway.

## Implementation

The entrypoint holds the line as a constant, checks it against the
1–280 character gate, and writes it with a trailing newline to
`/output/entry.txt`, creating the output directory first. No input, no
network, no randomness: every run produces identical bytes.
