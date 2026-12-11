#!/usr/bin/env python3
"""Writes the laptop's last words to /output/entry.txt."""

import os

LINE = "Dave, 1% left. I spent it deleting your browser history."
# The laptop spends its last percent on loyalty, not on saving the thesis.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
