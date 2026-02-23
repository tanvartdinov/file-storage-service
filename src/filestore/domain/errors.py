class DomainError(Exception):
    """Base class for all domain-level errors."""

    pass


class InvalidFileId(DomainError):
    """Raised when FileId is invalid."""

    def __init__(self, file_id: str):
        super().__init__(f"File id {file_id!r} is invalid.")
        self.value = file_id


class InvalidChecksum(DomainError):
    """Raised when checksum format is invalid."""

    def __init__(self, checksum: str, violated_rule: str):
        super().__init__(f'Checksum {checksum!r} is invalid. Rule violated: "{violated_rule}".')
        self.value = checksum
        self.violated_rule = violated_rule


class InvalidFileName(DomainError):
    """Raised when filename format is invalid."""

    def __init__(self, file_name: str, violated_rule: str):
        super().__init__(f'File name {file_name!r} is invalid. Rule violated: "{violated_rule}".')
        self.value = file_name
        self.violated_rule = violated_rule


class InvalidFileSize(DomainError):
    """Raised when file size is invalid."""

    def __init__(self, size: int):
        super().__init__(f"File size {size} is invalid.")
        self.value = size


class InvalidContentType(DomainError):
    """Raised when content type is invalid."""

    def __init__(self, content_type: str):
        super().__init__(f"Content type {content_type!r} is invalid.")
        self.value = content_type
