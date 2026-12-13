---
description: "Partition coefficient relating pathogen between dissolved and sorbed phases in surface runoff"
---

# kd

**Code reference:** `path_db(ibac)%kd` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_data_module.f90#L11)).

Partition coefficient used in percolation ([`path_ls_swrouting.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_swrouting.f90#L22-L23)) and sediment transport ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L31-L33)). It cancels out of the runoff equation ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L24-L25)).
