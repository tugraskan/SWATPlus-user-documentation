---
description: "Operation-specific value 2"
---

# var2

**Code reference:** `operation-specific value` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L378-L391)).

Operation-specific value 2 (position 16 in full-prefix rows). In 19-value rows, this slot holds ammoniacal N (`FERT`/`FERT-WET`/`MANURE`/`MANU`) or accumulated phosphorus stress (`HARVEST`/`KILL`/`HARV/KILL`). See [Management operation records](operation-records.md).

**Unit:** operation-dependent. The exact interpretation depends on the configured operation or constituent.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can place unrelated values under this heading; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L347-L357) before interpreting it positionally.

[Back to the output table](README.md).
