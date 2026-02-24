# quick_picks.py
import random

NUMBERS_PER_LINE = 6
MIN_NUMBER = 1
MAX_NUMBER = 45

def main():
    num_quick_picks = int(input("How many quick picks? "))

    for _ in range(num_quick_picks):
        quick_pick = generate_quick_pick()
        quick_pick.sort()  # sort numbers ascending
        # print each number right-aligned in width 2
        print(" ".join(f"{num:2d}" for num in quick_pick))

def generate_quick_pick():
    """Generate a single line of 6 unique random numbers between MIN_NUMBER and MAX_NUMBER."""
    numbers = []

    while len(numbers) < NUMBERS_PER_LINE:
        num = random.randint(MIN_NUMBER, MAX_NUMBER)
        if num not in numbers:  # avoid duplicates
            numbers.append(num)

    return numbers

main()
