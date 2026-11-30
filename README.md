# mcp-experiment
`rust_dictcomp.squares(n)` builds a Python dictionary in Rust, equivalent to
`{i: i * i for i in range(n)}` for integers from 0 through 100,000. The size
limit bounds work per call and keeps the squares within the Rust integer range.
The function does not evaluate Python expression strings.

With Rust and Python installed, run in a virtual environment:

```sh
python -m pip install .
python -c 'from rust_dictcomp import squares; print(squares(4))'
python -m unittest discover -s tests
```

Expected example output: `{0: 0, 1: 1, 2: 4, 3: 9}`.
