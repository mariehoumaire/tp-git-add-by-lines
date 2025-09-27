

# main.py v2
from argparse import ArgumentParser
from fibonacci import fibo_cached

parser = ArgumentParser()
parser.add_argument("n", type=int)
args = parser.parse_args()
n = args.n

print(f"fibo_cached({n}) = {fibo_cached(n)}")