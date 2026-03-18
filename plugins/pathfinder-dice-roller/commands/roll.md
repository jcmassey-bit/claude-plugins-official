---
description: Roll dice for Pathfinder 2E. Accepts standard dice notation with optional DC for degree of success. Usage: /roll <notation> [dc:N]
argument-hint: <notation> [dc:N]
allowed-tools:
  - Bash
---

Roll dice using PF2E rules.

## Argument Parsing

Parse the argument string for:
1. **Dice notation**: A string matching `XdY`, `XdY+Z`, or `XdY-Z` (e.g. `1d20+5`, `2d6`, `d8-1`)
2. **DC**: Optional `dc:N` or `dc N` or just a bare integer after the notation (e.g. `dc:18`, `dc 18`, `18`)

If no argument is given, default to `1d20`.

## Execution

Find and run the roll script:

```bash
SCRIPT=$(find ~/.claude/plugins -path '*/pathfinder-dice-roller/skills/pf2e-dice/scripts/roll.py' 2>/dev/null | head -1)
python3 "$SCRIPT" <notation> [dc]
```

Pass the DC as a positional argument if provided.

## Output

Display the script output directly. If a DC was provided and the roll is a d20, the degree of success will be shown automatically.

## Examples

`/roll 1d20+7`
→ Rolls 1d20 and adds 7, shows total

`/roll 1d20+7 dc:15`
→ Rolls 1d20+7 and shows degree of success vs DC 15

`/roll 2d6+4`
→ Rolls 2d6 and adds 4, shows individual dice and total

`/roll d4`
→ Rolls a single d4

`/roll 1d20+12 19`
→ Attack roll +12 vs AC 19 with degree of success
