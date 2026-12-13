---
description: "Aquifer number"
---

# unit

**Code reference:** `iaq` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L36)).

**Printed header value:** `unit` ([header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_aquifer.f90#L41)).

The header record stores the name in an 8-character field with surrounding blanks. `iaq` is the index into the per-aquifer records, such as `asaltb_d(iaq)`, written on the same line.

**Type:** integer (format `2i8`). **Unit:** n/a.

[Back to the output table](../aquifer-salt.md).
