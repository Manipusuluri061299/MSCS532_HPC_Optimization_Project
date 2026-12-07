# HPC optimization prototype
Synthetic insurance factor lookup: sequential search versus a reusable hash index. Inspired by caching/lookup tables in Azad et al. (2023), https://doi.org/10.1109/MSR59073.2023.00037. This is a single-process educational analogy, not a parallel HPC experiment.

Run `python -m unittest -v` and `python benchmark.py` from this directory. No dependencies. Five repetitions, median wall-clock times, fixed seed, 500 requests per size. Data generation excluded; end-to-end indexed timing includes index construction. Separate tracemalloc runs measure incremental peak Python allocations, not total process memory. Input keys are unique; duplicates rejected by index builder. All factors and premiums are synthetic. Results depend on machine and workload.
