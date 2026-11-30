from collections.abc import Callable, Iterable

def list_comprehension[T, R](
    iterable: Iterable[T],
    transform: Callable[[T], R],
    predicate: Callable[[T], object] | None = ...,
) -> list[R]: ...
