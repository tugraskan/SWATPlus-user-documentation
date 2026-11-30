---
description: Management operations schedule name printed in HRU losses output files (header-only at other levels).
---

# mgt_ops

**Code reference:** [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81-L85), [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L443)

Management operations schedule name (`lum(ilu)%mgt_ops`) assigned to the HRU land-use definition.

**Unit:** Text label (`null` printed in the units record, [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L469)).

Only the full-HRU writer (`hru_ls_*`) writes `lum(ilu)%mgt_ops` across daily, monthly, yearly, and average-annual records ([`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81-L281)). Although `mgt_ops` appears in the shared 22-column header and units record ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L443)), `basin_ls_*`, `lsunit_ls_*`, and `hru-lte_ls_*` stop writing data at `satexn` (19 columns) and omit this value.
