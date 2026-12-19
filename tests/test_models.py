import pytest
from pydantic import ValidationError

from python_advanced.models import JobPosting


def test_valid_posting():
    job = JobPosting(
        title="Backend Dev",
        company="Acme",
        url="https://acme.com/j/1",
        posted_on="2026-12-20",
    )
    assert job.title == "Backend Dev"


def test_empty_title_rejected():
    with pytest.raises(ValidationError):
        JobPosting(
            title="", company="Acme", url="https://acme.com/j/1", posted_on="2026-12-20"
        )
