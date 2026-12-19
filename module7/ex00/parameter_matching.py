#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
else:
    target = sys.argv[1]
    guess = input("What was the parameter? ")
    if guess == target:
        print("Good job!")
    else:
        print("Nope, sorry...")