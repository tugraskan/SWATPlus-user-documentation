---
description: Channel sediment soft-calibration switch.
---

# chsed

**Code reference:** `cal_codes%chsed` ([read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_read_codes.f90#L34), [output](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_control.f90#L108-L159)).

Intended switch (`"y"` or `"n"`, struct default `"n"`) for channel-sediment soft calibration. In SWAT+ dev (`9ad57fee`), setting `"y"` accumulates channel widening, downcutting, and headcut averages in [`calsoft_sum_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_sum_output.f90#L152) and [`calsoft_ave_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_ave_output.f90#L97) (only when `sed`, `plt`, `hyd_hru`, and `hyd_hrulte` are all `"n"`) and writes `hru-new.cal` entries at [`calsoft_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_control.f90#L159), but no routine updates `chcal%ord%prm%erod`.
