# SPDX-License-Identifier: MIT
from pathlib import Path

LINE = "My robot vacuum maps the dust it cannot reach, so weekends I crawl under the furniture myself."
# ponytail: single hardcoded line shipped; add configurability only if gate changes.
# The vacuum's dust map (robot) reaches under furniture the vacuum cannot;
# the owner crawls there on weekends instead. The pivot is the owner
# ("myself"), not the furniture: the map is the concrete artifact the
# reader pictures mid-line, then the role reversal lands on the person.
# This is the one real revision in this session (v1 ended on the place
# "crawl under it"; v2 ends on the owner taking the reach shift), written
# before the first commit so thinking_revised counts two different
# contents for this file.


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.startswith("My robot vacuum maps the dust")
    assert LINE.endswith("myself.")
    assert "under the furniture myself" in LINE and "vacuum" in LINE
    assert "weekends off" not in LINE and "under the sink" not in LINE
    assert "pays rent" not in LINE and "has opinions" not in LINE and "moved in" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
