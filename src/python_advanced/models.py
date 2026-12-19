from datetime import date

from pydantic import BaseModel, Field, HttpUrl


class JobPosting(BaseModel):
    title: str = Field(min_length=1)
    company: str
    location: str | None = None
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)
    skills: list[str] = []
    url: HttpUrl
    posted_on: date
