---
description: "Record number"
---

# i

**Code reference:** `i` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L24), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L75)).

Dummy leading record identifier on the land-use-group row (`integer`, dimensionless, default `0`). It is read into the local loop counter `i` and immediately overwritten by subsequent loops. Note also that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`9ad57fee`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
