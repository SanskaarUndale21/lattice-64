"""The course must keep working: every example runs, every local link and picture exists, no lesson is orphaned."""
import glob
import os
import re
import subprocess
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PAGES = [os.path.join(ROOT, "README.md")] + sorted(glob.glob(os.path.join(ROOT, "docs", "*.md")) + glob.glob(os.path.join(ROOT, "learn", "*.md")))


@pytest.mark.parametrize("path", sorted(glob.glob(os.path.join(ROOT, "learn", "code", "*.py"))), ids=os.path.basename)
def test_example_runs(path):
    r = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip()


@pytest.mark.parametrize("page", PAGES, ids=lambda p: os.path.relpath(p, ROOT))
def test_local_links_exist(page):
    for target in re.findall(r"\]\(([^)#]+)", open(page).read()):
        if not target.startswith("http"):
            assert os.path.exists(os.path.join(os.path.dirname(page), target)), target


def test_every_lesson_and_picture_is_used():
    text = {p: open(p).read() for p in PAGES}
    index = text[os.path.join(ROOT, "learn", "README.md")]
    for p in glob.glob(os.path.join(ROOT, "learn", "[0-9]*.md")):
        assert os.path.basename(p) in index
    everything = "".join(text.values())
    for p in glob.glob(os.path.join(ROOT, "learn", "images", "*")):
        assert "images/" + os.path.basename(p) in everything, p
