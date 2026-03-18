#!/usr/bin/env python3
"""Pathfinder 2E dice roller with degree of success calculations."""

import random
import re
import sys


def parse_dice(notation):
    """Parse dice notation like '2d6+3', '1d20', 'd20', '4d6-2'."""
    pattern = r'^(\d*)d(\d+)([+-]\d+)?$'
    match = re.match(pattern, notation.lower().strip())
    if not match:
        return None
    count = int(match.group(1)) if match.group(1) else 1
    sides = int(match.group(2))
    modifier = int(match.group(3)) if match.group(3) else 0
    return count, sides, modifier


def roll_dice(count, sides, modifier=0):
    """Roll count dice with given sides and apply modifier."""
    rolls = [random.randint(1, sides) for _ in range(count)]
    total = sum(rolls) + modifier
    return rolls, total


def pf2e_degree(total, dc, natural_roll=None):
    """
    Determine PF2E degree of success for a d20 check.

    Returns one of: Critical Success, Success, Failure, Critical Failure
    """
    if total >= dc + 10:
        degree = "Critical Success"
    elif total >= dc:
        degree = "Success"
    elif total <= dc - 10:
        degree = "Critical Failure"
    else:
        degree = "Failure"

    # Natural 20 improves degree by one step
    if natural_roll == 20:
        if degree == "Failure":
            degree = "Success"
        elif degree == "Critical Failure":
            degree = "Failure"
        elif degree == "Success":
            degree = "Critical Success"
    # Natural 1 worsens degree by one step
    elif natural_roll == 1:
        if degree == "Critical Success":
            degree = "Success"
        elif degree == "Success":
            degree = "Failure"
        elif degree == "Failure":
            degree = "Critical Failure"

    return degree


DEGREE_ICONS = {
    "Critical Success": "✦",
    "Success": "✓",
    "Failure": "✗",
    "Critical Failure": "✦✗",
}


def main():
    if len(sys.argv) < 2:
        print("Usage: roll.py <dice-notation> [dc]")
        print("Examples:")
        print("  roll.py 1d20+5")
        print("  roll.py 1d20+5 18")
        print("  roll.py 2d6+3")
        sys.exit(1)

    notation = sys.argv[1]
    dc = int(sys.argv[2]) if len(sys.argv) > 2 else None

    result = parse_dice(notation)
    if not result:
        print(f"Error: Invalid dice notation '{notation}'")
        print("Expected format: XdY, XdY+Z, or XdY-Z (e.g. 1d20, 2d6+3, d4-1)")
        sys.exit(1)

    count, sides, modifier = result
    rolls, total = roll_dice(count, sides, modifier)
    natural = sum(rolls)

    # Build output
    mod_str = ""
    if modifier > 0:
        mod_str = f" + {modifier}"
    elif modifier < 0:
        mod_str = f" - {abs(modifier)}"

    notation_display = f"{count}d{sides}{mod_str}"

    print(f"Rolling {notation_display}")
    print(f"{'─' * 30}")

    if count > 1:
        print(f"Dice:     {rolls}")
        print(f"Sum:      {natural}")
    else:
        print(f"Roll:     {rolls[0]}")

    if modifier != 0:
        print(f"Modifier: {'+' if modifier > 0 else ''}{modifier}")

    print(f"Total:    {total}")

    if dc is not None:
        if count == 1 and sides == 20:
            nat = rolls[0]
            degree = pf2e_degree(total, dc, natural_roll=nat)
            icon = DEGREE_ICONS.get(degree, "")
            print(f"{'─' * 30}")
            print(f"DC {dc} → {icon} {degree}")
            if nat == 20:
                print("  (Natural 20: degree improved one step)")
            elif nat == 1:
                print("  (Natural 1: degree worsened one step)")
        else:
            print(f"  (Degree of success only applies to d20 checks)")


if __name__ == "__main__":
    main()
