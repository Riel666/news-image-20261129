#!/usr/bin/env python3
"""news-image-20261129 entry: copy the artwork to /output/entry.png.

The artwork is entry.png beside this file: a one-page newspaper front
page summing up Sunday 29 November 2026 in six stories (Spain votes in
a snap general election, 38.7 million voters deciding 350 seats; Taiwan's
KMT wins the local polls and the nuclear referendum passes with 62%
voting yes; hackers breach the US Air Force's flagship Cloud One
platform; Netanyahu offers a unity deal with rival Eisenkot serving
first as prime minister; a school blast in Kunar kills 10 and wounds
110, most of them children; and Spain reaches the Davis Cup final with
a 2-0 win over Great Britain).
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
