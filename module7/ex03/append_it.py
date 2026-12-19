#!/usr/bin/env python3
import sys

params = sys.argv[1:]
if not params:
    print("none")
else:
    for param in params:
        idx = param.rfind("ism")
        if idx != -1 and idx + 3 == len(param):
            continue
        print(f"{param}ism")