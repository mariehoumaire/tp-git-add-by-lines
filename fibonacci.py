"""
la suite de fibonacci
"""

def fibo(n):
    """
    # une implémentation naïve et inefficace
    """
    if n <= 1:
        return n
    else:
        return fibo(n-1) + fibo(n-2)


# fibonacci.py v1
from functools import cache

@cache
def fibo_cached(n):
    """
    Fibonacci optimisée par caching (complexité linéaire)
    """
    if n <= 1:
        return n
    else:
        return fibo_cached(n-1) + fibo_cached(n-2)

