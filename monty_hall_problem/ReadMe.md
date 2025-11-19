# Monty Hall Problem — Simulation

This small project demonstrates the Monty Hall problem by simulating trials where a contestant either stays with their initial choice or switches after the host reveals a goat behind one of the other doors.

Files
- `main.py` — simple command-line runner that simulates many trials and prints the win counts and percentages for both strategies.
- `test.ipynb` — a Jupyter notebook with the same simulation, useful for interactive exploration and tweaking.

Requirements
- Python 3.8+ (the code uses only the standard library)

Quick usage
From the project root run:

```fish
python main.py
```

This runs 10,000 trials (default in `main.py`) and prints the number and percentage of wins when staying vs switching.

Try the notebook
Open `test.ipynb` in Jupyter / VS Code and run the cells. It contains the `monty_hall` function and a cell that runs many trials for both strategies.

Notes and recommendations
- The simulation relies on randomness. For stable results across runs, set a random seed at the top of the script (e.g., `random.seed(0)`).
- Running very large trial counts (millions) may take a while and use noticeable CPU. You can reduce `n` in the notebook if you just want a quick demo.
- The correct theoretical probabilities are roughly:
  - Stay: ~33.33% wins
  - Switch: ~66.67% wins

Common pitfalls
- Do not mutate a shared list of door contents between trials. The code uses a copy of the initial `choices` list per trial to avoid leaking state between runs.
- Always ensure the function returns consistent types (integers 0/1 here) so aggregations like `sum()` work correctly.

If you'd like, I can:
- Add a small CLI flag to `main.py` to change the number of trials.
- Add an option to seed the RNG for reproducible runs.
- Create a small test file that asserts the switching strategy wins more often than staying on average.

Let me know which of those extras you'd like and I'll add them.



