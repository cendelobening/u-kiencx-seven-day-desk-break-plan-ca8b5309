# Seven-Day Desk-Break Plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/cendelobening/u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/cendelobening/u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

A one-page, seven-day desk-break plan for office workers. Each day has one
routine of five minutes or less, no equipment, that you can do seated or
standing at your desk. The week covers the four things desk work strains
most: neck and shoulders, eyes, posture, and breathing — with a full reset
on day seven.

## The plan

```
Seven-Day Desk-Break Plan

Day 1 - Neck & shoulders, 10am: Sit tall, roll shoulders back 10 times. Tilt right ear to right shoulder, hold 20 seconds; repeat left.
Day 2 - Eye rest, after lunch: Look 6 metres away for 20 seconds, blink slowly 10 times. Repeat twice, then close eyes for 10 seconds.
Day 3 - Posture, 3pm: Stand, feet hip-width apart. Squeeze shoulder blades together 5 seconds, relax; repeat 6 times. Sit, feet flat.
Day 4 - Breathing, before meetings: Breathe in 4, out 6, 6 rounds. Shoulders down, jaw relaxed, hands in lap.
Day 5 - Back & hips, 10am: Stand behind your chair, hold its back, step one foot back, press heel down 20 seconds; switch sides. Sit, arch lower back 5 times.
Day 6 - Wrists & hands, 3pm: Arms forward, palms down. Pull fingers back gently with the other hand, hold 15 seconds each side. Make 10 slow fists.
Day 7 - Full reset, end of day: Stand tall, reach arms overhead, hold 20 seconds. Roll shoulders back 10 times, then breathe in 4, out 6, 4 rounds.
```

## Why it should win

- **Safe first:** every movement is slow, gentle, and seated or standing at
  the desk — no twisting, no loading, no balance risk, nothing that needs
  supervision.
- **Specific:** each day names the exact moves, the hold time or rep count,
  and the time of day to do it, so nothing is left to guess.
- **Beginner-proof:** a first-timer can read a day cold and finish it in
  under five minutes with no equipment and no prior knowledge.
- **Real desk strain:** the week hits eyes, neck, shoulders, back, hips,
  wrists, posture, and breathing — the exact places a day at a desk hurts.

## How to run it

```sh
python3 main.py
```

Python 3.13, standard library only — nothing to install. It writes the plan
to `$OUTPUT_DIR/entry.txt` (default `/output`), validates the 1–1000
character gate, writes atomically, and sets the file mode to 0644.
