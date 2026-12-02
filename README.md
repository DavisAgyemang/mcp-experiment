# mcp-experiment
## Text cleaner

`remove_symbols` deletes characters in the Unicode punctuation (`P`) and symbol (`S`) categories. It does not insert spaces or normalize the remaining text, so `well-known` becomes `wellknown`.

```python
from text_cleaner import remove_symbols

assert remove_symbols("Hello, 世界! €5") == "Hello 世界 5"
```

Run the tests from the repository root with `python -m unittest`.
