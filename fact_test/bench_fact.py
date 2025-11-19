"""Benchmark script for fact and fact_b

This reproduces the `fact` and `fact_b` implementations found in `src/test.ipynb`
and measures their execution time for a few values of n.
"""
import time
import math


def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)


def fact_b(n):

    i = 1
    resualt = 1

    while i != n:
        resualt = resualt * i
        i += 1
    return resualt


def measure(func, n, iterations):
    # run the function `iterations` times and return total time and one sample result
    start = time.perf_counter()
    result = None
    for _ in range(iterations):
        result = func(n)
    end = time.perf_counter()
    return end - start, result


def human_time(s):
    # return time in ns/µs for readability
    if s < 1e-6:
        return f"{(s * 1e9):.2f} ns"
    return f"{(s*1e6):.2f} µs"


if __name__ == "__main__":
    # choose test sizes and iterations (adapt iterations so calls take measurable time)
    tests = [5, 10, 50, 100]
    print("Benchmarking fact (recursive) and fact_b (iterative as in notebook)\n")

    for n in tests:
        # avoid recursion limit issues for very large n with recursive version
        iter_fact = 20000 if n <= 10 else 2000 if n <= 50 else 200
        iter_fact_b = iter_fact

        t_rec, r_rec = measure(fact, n, iter_fact)
        t_it, r_it = measure(fact_b, n, iter_fact_b)

        per_rec = t_rec / iter_fact
        per_it = t_it / iter_fact_b

        correct = math.factorial(n)

        print(f"n = {n}")
        print(f"  recursive fact: total={t_rec:.6f}s, calls={iter_fact}, avg={per_rec*1e6:.3f} µs/call, sample_result={r_rec}")
        print(f"  iterative fact_b: total={t_it:.6f}s, calls={iter_fact_b}, avg={per_it*1e6:.3f} µs/call, sample_result={r_it}")
        if r_rec != correct:
            print(f"    -> recursive result differs from math.factorial (math={correct})")
        if r_it != correct:
            print(f"    -> iterative result differs from math.factorial (math={correct})")
        # show which is faster
        if per_rec < per_it:
            print(f"  -> recursive is faster by {(per_it/per_rec):.2f}x\n")
        else:
            print(f"  -> iterative is faster by {(per_rec/per_it):.2f}x\n")

    print("Done.")
