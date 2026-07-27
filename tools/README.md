# tools

`make_banner.py` regenerates `../banner.svg` from the outlines in `fonts/`.

```bash
python3 -m venv .venv && .venv/bin/pip install fonttools brotli
.venv/bin/python tools/make_banner.py > banner.svg
```

The two woff2 files are the primary Latin subsets Google Fonts serves for Anton
and JetBrains Mono — the same files saranshrana.com loads, so the profile and the
site are set in identical type. `brotli` is required: woff2 is brotli-compressed
and fontTools cannot open these without it.
