---
description: "Record type of an outputs.gw line"
---

# record_type

**Code reference:** `split_fields(1)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L185), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L616)).

Record type, written exactly as shown (lower case):

* `observation_cell`: the value is a cell to report in the observation output.
* `head_output_time`: older type; the date is stored but produces no output.
* `detail_debug_cell`: older type; the cell number is stored but not used.

Other text is skipped without a message ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L616-L627)).
