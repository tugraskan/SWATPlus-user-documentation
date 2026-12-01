---
description: "Base heat-unit fraction"
---

# phubase

**Code reference:** `phubase(j)` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_module.f90#L471)).

Base heat-unit fraction. This nominal field meaning applies to operation rows with the matching full prefix.

**Unit:** fraction.

This field belongs to a fixed or event-style report rather than the standard daily/monthly/yearly/average-annual series.

The [family warning](README.md) describes abbreviated management rows and a source write that expands the residue record. Those rows can place unrelated values under this heading; inspect the operation and its [write list](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L347-L357) before interpreting it positionally. The printed units row says `deg_c`, but the [base heat-unit update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L230-L232) accumulates a normalized fraction.

[Back to the output table](README.md).
