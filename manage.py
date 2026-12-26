"""Astra AutoRoute setup wizard. Python 3.10+ standard library only."""
import argparse
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path
from urllib.request import urlopen

VERSION = "1.1.0"
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "skills" / "astra-autoroute"
DEST = Path.home() / ".agents" / "skills" / SOURCE.name
LATEST = "https://api.github.com/repos/Trollmego/astra-autoroute/releases/latest"


def files(folder):
    if folder.is_symlink() or not (folder / 'SKILL.md').is_file():
        raise ValueError("Expected an ordinary, complete skill folder.")
    result = {}
    for p in folder.rglob('*'):
        if p.is_symlink() or getattr(p.lstat(), 'st_file_attributes', 0) & 1024:
            raise ValueError("Links are not supported.")
        if p.is_file():
            result[p.relative_to(folder).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result


def check_update():
    with urlopen(LATEST, timeout=5) as response:
        tag = json.load(response)['tag_name']
    if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+', tag):
        raise ValueError("Unexpected release number.")
    newer = tuple(map(int, tag[1:].split('.'))) > tuple(map(int, VERSION.split('.')))
    print("Setup version", VERSION, "| Latest release", tag)
    if newer:
        print("New version available at https://github.com/Trollmego/astra-autoroute/releases/latest")


def run(action):
    if action == 'check':
        check_update()
        return
    if DEST.is_symlink() or (DEST.exists() and getattr(DEST.lstat(), 'st_file_attributes', 0) & 1024):
        raise ValueError("The destination is a link. No changes made.")
    if action == 'verify':
        if files(DEST) != files(SOURCE):
            raise ValueError("Installed files differ from this package.")
        print("Verified all skill files for", VERSION)
        return
    if action == 'remove':
        if files(DEST) != files(SOURCE):
            raise ValueError("Different or modified files found. Nothing removed.")
        backup = Path(tempfile.mkdtemp(prefix="autoroute-backup-", dir=DEST.parent.parent)) / DEST.name
        DEST.rename(backup)
        print("Uninstalled. Backup:", backup)
        print("Remove any automatic mode instructions you added yourself.")
        return
    if DEST.exists():
        raise ValueError("Already installed. Verify or uninstall with the matching setup package first.")
    expected = files(SOURCE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DEST.parent) as stage:
        copy = Path(stage) / SOURCE.name
        shutil.copytree(SOURCE, copy)
        if files(copy) != expected or DEST.exists():
            raise ValueError("Could not verify the new copy.")
        copy.rename(DEST)
    run('verify')
    print("Installed. Start a new chat and try $astra-autoroute Explain git status.")


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", nargs="?", choices=['install','verify','check','remove'])
    action = cli.parse_args().action
    try:
        if not action:
            print("Astra AutoRoute", VERSION, "\nTarget:", DEST)
            print("Checking GitHub for a new release. No update is installed automatically.")
            try:
                check_update()
            except (OSError, ValueError, KeyError):
                print("Update check unavailable. Local setup still works.")
            action = {'1':'install','2':'verify','3':'remove'}.get(input(
                "1  Install and verify\n2  Verify files\n3  Uninstall and keep a backup\nEnter to cancel > ").strip())
        if action:
            run(action)
    except (ValueError, KeyError, OSError, EOFError) as error:
        raise SystemExit("Setup stopped. " + str(error))
