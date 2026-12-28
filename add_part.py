"""Used by the "Add today's part" workflow: copy the next part into the project."""
import datetime
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

PARTS = Path(__file__).resolve().parent / "days"
REPO = Path(sys.argv[1]).resolve()
EXTRA = len(sys.argv) > 2 and sys.argv[2] == "true"
PROGRESS = REPO / ".github" / "progress.json"


def git(*args):
    subprocess.run(["git", "-C", str(REPO), *args], check=True)


def report(text):
    print(text)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as file:
            file.write(text + "\n\n")


progress = json.loads(PROGRESS.read_text())
today = datetime.date.today().isoformat()
total = len(list(PARTS.iterdir()))
day = progress["done"] + 1
if day > total:
    report("All parts are done. Now add your own ideas to the project!")
    sys.exit()
if progress["last"] == today and not EXTRA:
    report("Today's part is already added. Come back tomorrow, or tick the extra box.")
    sys.exit()

root = PARTS / f"{day:02}"
info = json.loads((root / "info.json").read_text(encoding="utf-8"))
names = []
for source in sorted((root / "files").rglob("*")):
    if source.is_file():
        name = source.relative_to(root / "files")
        (REPO / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, REPO / name)
        names.append(name.as_posix())

subprocess.run([sys.executable, "-m", "unittest", "discover"], cwd=REPO, check=True)
PROGRESS.write_text(json.dumps({"done": day, "last": today}) + "\n")
git("add", "--", ".github/progress.json", *names)
git("commit", "-m", info["message"])
git("push", "origin", "HEAD")
report(f"### Day {day} of {total}: {info['message']}")
report(f"**Run it:** `{info['try']}`")
report(f"**Learn:** {info['learn']}")
