#!/usr/bin/env python3
"""Static site generator for the 22-page BizLibrary Jobs/Ive redesign preview."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pages_core import build_core_pages
from pages_products import build_product_pages
from pages_solutions import build_solution_pages
from pages_pricing import build_pricing


def main():
    all_pages = {}
    all_pages.update(build_core_pages())
    all_pages.update(build_product_pages())
    all_pages.update(build_solution_pages())
    all_pages["pricing.html"] = build_pricing()

    for rel_path, html in sorted(all_pages.items()):
        if rel_path == "index.html":
            continue  # V3 homepage is bespoke; never regenerated
        out_path = os.path.join(ROOT, rel_path)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)

    print(f"Generated {len(all_pages) - 1} subpages cleanly in {ROOT}:")
    for k in sorted(all_pages.keys()):
        print(f"  - {k}")


if __name__ == "__main__":
    main()
