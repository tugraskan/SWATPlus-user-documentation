---
description: Extra example-file token; not read by SWAT+ main (6f515368) and dev (aa4179fe)
---

# WEIR

The shipped `wetland.wet` example includes an eighth token labeled `WEIR`. SWAT+ main (6f515368; unchanged on dev aa4179fe) reads only the ID followed by `name`, `init`, `hyd`, `rel`, `sed`, and `nut`; this trailing token is ignored and does not select a record in `weir.res`.
