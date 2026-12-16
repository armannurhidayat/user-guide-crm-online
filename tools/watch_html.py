"""Rebuild user-guide-crm/index.html whenever a chapter is saved.

Usage (from the user-guide-crm folder):  python3 tools/watch_html.py
Stop with Ctrl+C. Watches the *.md files, README.md, the images/ folder and the
build scripts; checks every second and rebuilds once the files stop changing.
"""
import os
import subprocess
import sys
import time

TOOLS = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.dirname(TOOLS)
BUILD = os.path.join(TOOLS, "build_html.py")


def snapshot():
    """mtime of every watched file, so adds, edits, renames and deletes all show up."""
    files = {}
    for name in os.listdir(GUIDE):
        if name.endswith(".md"):
            files[name] = os.path.getmtime(os.path.join(GUIDE, name))
    for name in ("build_html.py", "md2pdf.py"):
        files["tools/" + name] = os.path.getmtime(os.path.join(TOOLS, name))
    for root, _, names in os.walk(os.path.join(GUIDE, "images")):
        for name in names:
            path = os.path.join(root, name)
            files[os.path.relpath(path, GUIDE)] = os.path.getmtime(path)
    return files


def build(reason):
    stamp = time.strftime("%H:%M:%S")
    # A fresh process each time, so changes to the build scripts themselves are picked up
    result = subprocess.run([sys.executable, BUILD], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"[{stamp}] index.html diperbarui ({reason})", flush=True)
    else:
        print(f"[{stamp}] GAGAL membuat index.html ({reason}):\n{result.stderr.strip()}", flush=True)


def main():
    print(f"Memantau {GUIDE}. Simpan file .md untuk memperbarui index.html. Berhenti: Ctrl+C", flush=True)
    previous = snapshot()
    build("mulai")
    while True:
        time.sleep(1)
        current = snapshot()
        if current == previous:
            continue
        changed = sorted(k for k in current.keys() | previous.keys() if current.get(k) != previous.get(k))
        # Wait until saving is finished (editors may write a file in several steps)
        while True:
            time.sleep(0.5)
            settled = snapshot()
            if settled == current:
                break
            current = settled
        previous = current
        build(", ".join(changed[:3]) + (f" +{len(changed) - 3} file" if len(changed) > 3 else ""))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBerhenti.")
