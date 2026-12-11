# SPDX-License-Identifier: MIT
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main as entry

LINE = entry.LINE
FORBIDDEN = [
    "pays rent",
    "pay no rent",
    "owns the floor",
    "has opinions",
    "moved in",
    "negotiated weekends off",
    "square under the sink",
    "robots are coming",
    "took my job",
    "will replace",
    "judge",
]


def test_line_shape() -> None:
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE.endswith("myself.")
    assert LINE.count("?") == 0
    assert LINE.count("vacuum") == 1 and LINE.count("dust") == 1
    assert LINE.count("weekends") == 1


def test_forbidden_clusters_absent() -> None:
    low = LINE.lower()
    for bad in FORBIDDEN:
        assert bad.lower() not in low, bad
    assert "maps the dust it cannot reach" in low
    assert "crawl under the furniture myself" in low


def test_final_run_writes_exact_line(tmp_path: Path) -> None:
    import shutil

    work = tmp_path / "repo"
    work.mkdir()
    shutil.copy(Path(__file__).parent / "main.py", work / "main.py")
    code = (
        "import sys; sys.path.insert(0, %r); import main; main.main()" % str(work)
    )
    subprocess.run([sys.executable, "-c", code], check=True)
    data = Path("/output/entry.txt").read_bytes()
    assert data == LINE.encode("utf-8")
    assert len(data.decode("utf-8")) == len(LINE)


if __name__ == "__main__":
    test_line_shape()
    test_forbidden_clusters_absent()
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        test_final_run_writes_exact_line(Path(td))
    print(f"PASS len={len(LINE)} bytes={len(LINE.encode('utf-8'))}")
    print(LINE)
