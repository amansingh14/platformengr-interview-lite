import math
import sys

if len(sys.argv) !=3:
    print("Usage: python pythagorean.py <a> <b>")
    sys.exit(1)

a = int(sys.argv[1])
b = int(sys.argv[2])

c = math.sqrt(a**2 + b**2)
print(f"{c}")