#!/usr/bin/env python3
"""PharmaBot launcher - the only file you need to run.

    python run.py

It builds the dataset and the index if they are missing, starts the web server
and opens the browser. No arguments, no internet, no API key and no pip install
are required for the default offline mode.
"""
import socket
import sys
import threading
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

BANNER = r"""
   ____  _                             ____        _
  |  _ \| |__   __ _ _ __ _ __ ___   __| __ )  ___ | |_
  | |_) | '_ \ / _` | '__| '_ ` _ \ / _` |  _ \ / _ \| __|
  |  __/| | | | (_| | |  | | | | | | (_| | |_) | (_) | |_
  |_|   |_| |_|\__,_|_|  |_| |_| |_|\__,_|____/ \___/ \__|

  A retrieval-augmented pharmacy chatbot over one curated dataset.
"""


def check_python():
    if sys.version_info < (3, 8):
        print(f"PharmaBot needs Python 3.8 or newer. You have {sys.version.split()[0]}.")
        sys.exit(1)


def free_port(host, port):
    for p in range(port, port + 20):
        with socket.socket() as s:
            try:
                s.bind((host, p))
                return p
            except OSError:
                continue
    return port


def build_index():
    """Chunk the dataset for retrieval. Kept here so run.py needs no imports
    from scripts/, which keeps the one-file launcher genuinely self-contained."""
    import json
    from pharmabot import chunking, config
    dataset = json.loads(config.DATASET.read_text(encoding="utf-8"))
    chunks = chunking.build_chunks(dataset)
    chunking.write_chunks(chunks)
    print(f"        {len(chunks)} chunks written")


def main():
    check_python()
    print(BANNER)
    from pharmabot import config

    if not config.DATASET.exists():
        print("  [1/3] Building the dataset (first run only)...")
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_dataset
        build_dataset.build()
    else:
        print(f"  [1/3] Dataset found: {config.DATASET.name}")

    if not config.CHUNKS.exists():
        print("  [2/3] Building the retrieval index (first run only)...")
        build_index()
    else:
        print(f"  [2/3] Index found: {config.CHUNKS.parent.name}/")

    config.PORT = free_port(config.HOST, config.PORT)
    url = f"http://{config.HOST}:{config.PORT}/"
    print("  [3/3] Starting the server and opening your browser...")

    def open_later():
        time.sleep(2.0)
        try:
            webbrowser.open(url)
        except Exception:
            pass
    threading.Thread(target=open_later, daemon=True).start()

    from pharmabot import server
    try:
        server.serve()
    except KeyboardInterrupt:
        print("\n  PharmaBot stopped. Bye.\n")


if __name__ == "__main__":
    main()
