import os
import re
import sys
from pathlib import Path

import git


def add_githash() -> None:
    toml_filepath = Path(".") / "pyproject.toml"
    toml_filepath_new = Path(".") / ".temp" / "pyproject.toml"

    with open(toml_filepath, "r", encoding="utf-8") as toml_file:
        text = toml_file.read()
    githash = "LOCAL"

    repo = git.Repo(search_parent_directories=True)
    githash = repo.head.commit.hexsha[0:7]

    regex = '"githash"[ ]*=[ ]*"[0-9a-zA-Z]*"'
    found = re.search(regex, text)

    if found and found.group() != f'"githash" = "{githash}"':
        content = re.sub(regex, f'"githash" = "{githash}"', text)

        os.makedirs(Path(".") / ".temp", exist_ok=True)

        with open(toml_filepath_new, "w", encoding="utf-8") as file:
            file.write(content)
        print(f"pyproject.toml edited with githash: {githash}")

    else:
        print(f"pyproject.toml not edited, githash: {githash}")


if __name__ == "__main__":
    add_githash()
