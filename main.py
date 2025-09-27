

# main.py v1
import sys
from fibonacci import fibo_cached

n = int(sys.argv[1])
print(f"fibo_cached({n}) = {fibo_cached(n)}")