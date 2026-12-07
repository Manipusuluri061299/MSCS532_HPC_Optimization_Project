"""Synthetic rating factors; integer cents and basis points avoid float drift."""
import random

def generate(n, q=500):
    rng = random.Random(532)
    factors = [(('VA', i), 8000 + i % 4001) for i in range(n)]
    requests = [(('VA', rng.randrange(n)), rng.randrange(10000, 1000000)) for _ in range(q)]
    return factors, requests

def baseline(factors, requests):
    result = []
    for key, cents in requests:
        for candidate, factor in factors:
            if candidate == key:
                result.append((cents * factor + 5000) // 10000)
                break
        else:
            raise KeyError(key)
    return result

def build_index(factors):
    index = {}
    for key, factor in factors:
        if key in index:
            raise ValueError('Duplicate factor key')
        index[key] = factor
    return index

def indexed(index, requests):
    return [(cents * index[key] + 5000) // 10000 for key, cents in requests]
