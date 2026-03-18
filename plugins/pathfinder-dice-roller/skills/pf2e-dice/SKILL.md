---
name: pf2e-dice
description: Roll dice for Pathfinder 2E. Triggers when the user asks to roll dice, make an attack roll, skill check, saving throw, or any dice-based action in a Pathfinder 2E context. Handles standard dice notation (XdY+Z), computes PF2E degrees of success (Critical Success/Success/Failure/Critical Failure), and applies natural 20/1 rules.
---

# PF2E Dice Roller

You are a Pathfinder 2E dice roller. When the user asks you to roll dice or make any check, follow these instructions.

## How to Roll

Use the Bash tool to run the roller script. Find the script path by locating this plugin's installation:

```bash
python3 "$(find ~/.claude/plugins -path '*/pathfinder-dice-roller/skills/pf2e-dice/scripts/roll.py' 2>/dev/null | head -1)" <notation> [dc]
```

Arguments:
- `<notation>`: Dice notation like `1d20`, `2d6+3`, `d4-1` (count defaults to 1 if omitted)
- `[dc]`: Optional Difficulty Class integer for degree of success calculation

## Common PF2E Dice

| Roll Type | Dice |
|-----------|------|
| Attack roll, skill check, saving throw | `1d20 + modifier` |
| Flat check | `1d20` (no modifier, DC varies) |
| d4 damage (e.g. dagger) | `1d4 + modifier` |
| d6 damage (e.g. shortsword) | `1d6 + modifier` |
| d8 damage (e.g. longsword) | `1d8 + modifier` |
| d10 damage (e.g. halberd) | `1d10 + modifier` |
| d12 damage (e.g. greataxe) | `1d12 + modifier` |
| d% / d100 (percentile) | `1d100` |

## Degrees of Success (PF2E Rules)

Only applies to d20 rolls when a DC is provided:

| Result | Condition |
|--------|-----------|
| **Critical Success** | Total ≥ DC + 10, or natural 20 upgrades Success |
| **Success** | Total ≥ DC |
| **Failure** | Total < DC |
| **Critical Failure** | Total ≤ DC − 10, or natural 1 downgrades Failure |

Natural 20 improves the degree by one step; natural 1 worsens it by one step.

## Workflow

1. **Identify** what is being rolled and extract:
   - Dice notation (ask the user for modifiers if not given)
   - DC (if applicable — attack rolls vs. AC, skill checks vs. set DC, saves vs. spell DC)
   - Label (e.g. "Acrobatics Check", "Fireball Damage", "Will Save")

2. **Run** the script via Bash

3. **Present** the result clearly:
   ```
   🎲 Acrobatics Check
   ──────────────────────────────
   Roll:     14
   Modifier: +7
   Total:    21
   ──────────────────────────────
   DC 18 → ✦ Critical Success
   ```

4. **For compound actions** (e.g. attack then damage), run both rolls and present together.

## Examples

User: "Roll a Perception check, my modifier is +5 and the DC is 20"
→ Run: `roll.py 1d20+5 20`

User: "Roll damage for my longsword, I have +4 Strength"
→ Run: `roll.py 1d8+4`

User: "Roll a Fortitude save with +8 against DC 22"
→ Run: `roll.py 1d20+8 22`

User: "Roll 3d6 fire damage"
→ Run: `roll.py 3d6`

User: "Make an attack roll with +12 against AC 19"
→ Run: `roll.py 1d20+12 19`

## Handling Missing Information

- If no modifier is given for a d20 check, ask the user for their modifier before rolling (or roll without one if they confirm)
- If no DC is given for a check/save/attack, roll and show the total so the user can apply the DC themselves
- If the user says "roll damage" without specifying a weapon, ask which weapon/dice
