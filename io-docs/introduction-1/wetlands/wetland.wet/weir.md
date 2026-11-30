---
description: Extra example-file token; not read by SWAT+ dev (aa4179fe)
---

# WEIR

The shipped `wetland.wet` example includes an eighth token labeled `WEIR`. SWAT+ dev (aa4179fe) reads only the ID followed by `name`, `init`, `hyd`, `rel`, `sed`, and `nut`; this trailing token is ignored and does not select a record in `weir.res`.
