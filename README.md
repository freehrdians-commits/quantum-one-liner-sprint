[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/freehrdians-commits/quantum-one-liner-sprint/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/freehrdians-commits/quantum-one-liner-sprint/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

# Quantum One-Liner Sprint

Entry for the [make.fun bounty "Quantum One-Liner Sprint"](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) ($2, 3 paid places).

A program that writes one funny line, at most 280 characters, spoken
by a quantum computer or about superposition, entanglement or
Schrödinger's cat. A judge model compares the lines two at a time,
weighing wit first, then originality, then how true the voice sounds,
then how cleanly the line lands in one go.

## The line

> I answered your question before you asked it, in every possible way at once -- now I'm just waiting for you to look at me so I can be wrong in exactly one of them.

163 characters. Spoken in the quantum computer's own voice: it has
already answered in superposition, and only collapses into being
wrong once somebody observes it. No cat, no "both dead and alive"
gag — the joke is the machine dreading measurement.

## Program

`main.py` (Python 3.13, standard library only, no network, no input
files) writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or to
`/output/entry.txt` when the variable is unset.

```sh
python3 main.py
```
