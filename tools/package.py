"""Build the portable ZIP from tracked files. Run from the repository root."""
from pathlib import Path
import re
import subprocess
import sys
import zipfile

version = re.search(r'^VERSION = "([0-9.]+)"', Path("manage.py").read_text(), re.M)[1]
history = Path("CHANGELOG.md").read_text(encoding="utf8")
if not re.search(r"^## \[" + re.escape(version) + r"\].+\d{4}-\d{2}-\d{2}", history, re.M):
    sys.exit("Write a dated changelog for " + version + " before packaging.")
names = ["LICENSE","README.md","CHANGELOG.md","BENCHMARKS.md","measurements.csv","measurements-1.1.csv",
         "CONTRIBUTING.md","manage.py","Install-Windows.cmd","Setup-Windows.cmd","Uninstall-Windows.cmd",
         "Setup-Mac.command","Uninstall-Mac.command","assets","guides","skills"]
files = subprocess.check_output(["git","ls-files","--",*names],text=True).splitlines()
if set(names) - {name.split('/')[0] for name in files}:
    sys.exit("Stage the complete release first.")
with zipfile.ZipFile(sys.argv[1], "x") as z:
    for name in files:
        data = Path(name).read_bytes()
        if name.endswith((".cmd",".command")):
            data = data.replace(b"\r\n",b"\n")
            if name.endswith(".cmd"):
                data = data.replace(b"\n",b"\r\n")
        info = zipfile.ZipInfo(name)
        info.create_system = 3
        info.external_attr = (0o100755 if name.endswith(".command") else 0o100644) << 16
        z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
print("Packaged", version, len(files), "files")
