# Pathfinder 2E Dice Roller

A dice roller plugin for Pathfinder 2E that handles standard dice notation and automatically calculates degrees of success.

## Features

- Standard dice notation: `1d20`, `2d6+3`, `d8-1`, `4d6`, etc.
- PF2E degree of success: Critical Success / Success / Failure / Critical Failure
- Natural 20 (improves degree one step) and natural 1 (worsens degree one step)
- All standard dice: d4, d6, d8, d10, d12, d20, d100

## Usage

### Command

```
/roll <notation> [dc:N]
```

| Example | Description |
|---------|-------------|
| `/roll 1d20+5` | Basic d20 roll with +5 modifier |
| `/roll 1d20+5 dc:18` | Perception check with +5 vs DC 18 |
| `/roll 2d6+4` | Damage roll (e.g. shortsword with +4 Str) |
| `/roll 1d20+12 19` | Attack roll +12 vs AC 19 |
| `/roll d4` | Simple d4 roll |

### Natural Language (via skill)

Just ask naturally and Claude will roll for you:

- "Roll a Perception check, I have +7 and the DC is 20"
- "Make a Fortitude save with +9 against DC 24"
- "Roll longsword damage, I have +5 Strength"
- "Attack roll with +14 vs AC 22"
- "Roll 3d6 fire damage"

## Degree of Success Rules (PF2E)

Applies to d20 rolls when a DC is provided:

| Degree | Condition |
|--------|-----------|
| **Critical Success** | Total ≥ DC + 10, or natural 20 upgrades Success |
| **Success** | Total ≥ DC |
| **Failure** | Total < DC |
| **Critical Failure** | Total ≤ DC − 10, or natural 1 downgrades Failure |

## Installation

```
/plugin install pathfinder-dice-roller@claude-plugins-official
```
