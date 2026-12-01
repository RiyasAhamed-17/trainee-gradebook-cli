from dataclasses import dataclass, field
from .errors import ScoreRangeError


@dataclass
class TraineeRecord:
    name: str
    score: int
    grade: str = field(init=False)
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not 0 <= self.score <= 100:
            raise ScoreRangeError(self.score)

        if self.score >= 85:
            self.grade = "A"
        elif self.score >= 70:
            self.grade = "B"
        elif self.score >= 50:
            self.grade = "C"
        else:
            self.grade = "F"

    def to_dict(self):
        return {
            "name": self.name,
            "score": self.score,
            "grade": self.grade,
            "tags": self.tags
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            score=data["score"],
            tags=data.get("tags", [])
        )