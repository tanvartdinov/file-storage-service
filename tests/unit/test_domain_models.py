import pytest

from filestore.domain.errors import InvalidFileId
from filestore.domain.models import FileId


class TestFileId:
    def test_valid_fileid_created_success(self):
        fid = FileId("as-FE_3-53")
        assert str(fid) == "as-FE_3-53"

    def test_invalid_fileid_short_created_failed(self):
        with pytest.raises(InvalidFileId):
            FileId("as-FE53")

    def test_invalid_fileid_with_space_created_failed(self):
        with pytest.raises(InvalidFileId):
            FileId("as-FE 23_53")

    def test_invalid_fileid_with_exclamation_created_failed(self):
        with pytest.raises(InvalidFileId):
            FileId("as-FE!23_53")
