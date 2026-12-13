"""menu.py: the menu, reading what the user types, and showing the results.

Done for you: show_menu() prints the menu from the CONVERSIONS table.
Yours: TODO 3 to TODO 6. Run "python check.py" after each one.

run() does not call input() and print() by name: it gets them as ask and say. The real program passes
input and print; check.py passes stand-ins that type answers and collect the lines, which is how a program
that talks to a person can still be tested automatically.
"""
from __future__ import annotations

import math

from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '


def show_menu(say=print):
    """Print the menu: one column for each group (Length, Weight, Temperature). Done for you."""
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


# ------------------------------------------------------------------------------ TODO 3: the menu choice

def read_choice(text: str) -> int | None:
    text = text.strip()

    if text.lower() in QUIT_WORDS:
        return None

    if not text.isdecimal():
        raise ValueError(
            f'Enter a menu number in the range 0 to {len(CONVERSIONS)}.'
        )

    choice = int(text)

    if choice < 1 or choice > len(CONVERSIONS):
        raise ValueError(
            f'Enter a menu number in the range 0 to {len(CONVERSIONS)}.'
        )

    return choice

# ------------------------------------------------------------------------------ TODO 4: the amount
def read_number(text: str) -> float:
    text = text.strip().replace(',', '')

    if not text:
        raise ValueError(
            'Please type an amount, for example 12.5.'
        )

    try:
        number = float(text)
    except ValueError:
        raise ValueError(
            f'{text!r} is not a number. '
            'Please type digits, for example 12.5.'
        ) from None

    if not math.isfinite(number):
        raise ValueError(
            'This is not an amount you can convert.'
        )

    return number

# ------------------------------------------------------------------------------ TODO 5: the result line
def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    """10, 'km', 6.2137119, 'miles' -> '10.00 km = 6.21 miles': both numbers to two decimal places.
    A result that rounds to zero is shown as 0.00, never -0.00."""
    if round(result, 2) == 0:
        result = 0.0

    return f'{amount:.2f} {unit_from} = {result:.2f} {unit_to}'


# ------------------------------------------------------------------------------ TODO 6: the menu loop
def run(ask, say) -> int:
    """The whole program: show the menu once, then ask for a choice and an amount, again and again.
    ask(prompt) returns what the user typed; say(text) shows one line. Wrong input shows a message
    and asks again, so nothing the user types can crash the program. It stops on a quit choice, or
    when ask() raises EOFError (input ended) or KeyboardInterrupt (Ctrl + C).
    Returns how many conversions were done."""
    show_menu(say)
    done = 0

    while True:
        try:
            choice = read_choice(ask(PROMPT))

            if choice is None:
                break

            group, unit_from, unit_to, convert = CONVERSIONS[choice - 1]

            amount = read_number(ask(f'Amount in {unit_from}: '))

            result = convert(amount)

            say(format_result(amount, unit_from, result, unit_to))

            done += 1

        except ValueError as err:
            say(str(err))

        except (EOFError, KeyboardInterrupt):
            break

    return done