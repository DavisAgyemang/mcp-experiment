# mcp-experiment
## Rust list comprehension for Python

With Rust and Python 3 installed, run these commands in an activated virtual environment:

```sh
python -m pip install .
python -m unittest discover -s tests
```

```python
from rust_comprehension import list_comprehension

squares = list_comprehension(range(6), lambda x: x * x, lambda x: x % 2 == 0)
assert squares == [0, 4, 16]
```

`list_comprehension(iterable, transform, predicate=None)` behaves like
`[transform(x) for x in iterable if predicate(x)]`; omit the predicate to keep every item.
It propagates Python exceptions and raises `ValueError` on encountering a 1,000,001st input item, even if all items are filtered out.
It does not evaluate expression strings. Only supply trusted iterators and callbacks: they run normal Python code, and the item limit does not bound their memory use or execution time.
