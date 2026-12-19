import inspect
from pathlib import Path

from python_advanced.readers import high_salary, read_all, read_lines, timer

CSV_TEXT = (
    "title,company,salary\n"
    "Dev A,Acme,50000\n"
    "Dev B,Beta,60000\n"
    "Dev C,Gamma,70000\n"
)


def make_csv(tmp_path: Path) -> Path:
    path = tmp_path / "jobs.csv"
    path.write_text(CSV_TEXT, encoding="utf-8")
    return path


def test_read_lines_skips_header(tmp_path: Path) -> None:
    lines = list(read_lines(make_csv(tmp_path)))
    assert lines == [
        "Dev A,Acme,50000",
        "Dev B,Beta,60000",
        "Dev C,Gamma,70000",
    ]


def test_read_lines_is_generator(tmp_path: Path) -> None:
    gen = read_lines(make_csv(tmp_path))
    assert inspect.isgenerator(gen)


def test_high_salary_filters(tmp_path: Path) -> None:
    lines = read_lines(make_csv(tmp_path))
    result = list(high_salary(lines, 60000))
    assert result == ["Dev B,Beta,60000", "Dev C,Gamma,70000"]


def test_high_salary_none_match(tmp_path: Path) -> None:
    lines = read_lines(make_csv(tmp_path))
    assert list(high_salary(lines, 99999)) == []


def test_read_all_matches_lazy(tmp_path: Path) -> None:
    path = make_csv(tmp_path)
    assert read_all(path) == list(read_lines(path))


def test_timer_prints_label(capsys) -> None:  # type: ignore[no-untyped-def]
    with timer("demo"):
        pass
    assert "demo:" in capsys.readouterr().out