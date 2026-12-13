---
description: User-defined name of output file
---

# filename

**Code reference:** `ob_out(ii)%filename` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L268)).

User-defined output filename (`character(len=26)`; Fortran struct default: `""`). In [`object_read_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/object_read_output.f90#L100-L103), SWAT+ opens this file directly in the simulation working directory with record length `recl = 2000` on Fortran unit `6100 + i`.

When SWIFT output is enabled (`swift_out = 1` in `codes.bsn`), [`swift_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/swift_output.f90#L283) also writes this filename alongside the average-annual object hydrograph into `SWIFT/object_prt.swf`.
