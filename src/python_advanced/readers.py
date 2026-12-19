import time
from collections.abc import Generator, Iterator
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def timer(label: str) -> Generator[None, None, None]:
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.2f}s")


def read_lines(path: Path) -> Iterator[str]:
    """Yield one line at a time, never loading the whole file."""
    with path.open(encoding="utf-8") as f:
        next(f)  # skip header
        for line in f:
            yield line.rstrip("\n")


def high_salary(lines: Iterator[str], minimum: int) -> Iterator[str]:
    for line in lines:
        if int(line.split(",")[2]) >= minimum:
            yield line


def read_all(path: Path) -> list[str]:
    """Eager version, for comparison."""
    return path.read_text(encoding="utf-8").splitlines()[1:]