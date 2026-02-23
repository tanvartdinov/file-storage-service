import re
from dataclasses import dataclass

from .errors import InvalidFileId

_ID_PATTERN = re.compile(r"^[a-zA-Z0-9_-]+$")


@dataclass(frozen=True, slots=True)
class FileId:
    value: str

    def __post_init__(self):
        if not isinstance(self.value, str):
            raise InvalidFileId(self.value)
        if not self.value:
            raise InvalidFileId(self.value)
        if not (8 <= len(self.value) <= 64):
            raise InvalidFileId(self.value)
        if not _ID_PATTERN.match(self.value):
            raise InvalidFileId(self.value)

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"FileId({self.value!r})"
