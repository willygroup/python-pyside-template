import os
import shutil
import tempfile
from dataclasses import dataclass

from myproject.paths import Paths


def get_test_dirname() -> str:
    dirname = os.path.realpath(__file__)
    dirname = os.path.split(dirname)[0]
    return dirname


def prepare_env(suffix: str) -> str:
    tmp_dir = tempfile.mkdtemp("tmp_", suffix)
    Paths.init(tmp_dir)
    os.makedirs(Paths.files)
    return tmp_dir


def restore_env(directory: str) -> None:
    shutil.rmtree(directory, ignore_errors=True)


@dataclass
class TestData:
    def __init__(
        self, name: str, outcome: bool | None, params: tuple, expected: tuple
    ) -> None:
        self.name = name
        self.outcome = outcome
        self.params = params
        self.expected = expected
