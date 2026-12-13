---
description: "Record number"
---

# k

**Code reference:** `k` / index `i` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_elements.f90#L20-L21), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_elements.f90#L171-L174)).

Sequential element index (`integer`, dimensionless, range `1..imax`) indexing `acu_elem(i)` and referenced by [`elem_cnt`](../aqu_catunit.def/elem_cnt.md) in [`aqu_catunit.def`](../aqu_catunit.def/README.md). In [`aqu_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_elements.f90#L169), the maximum index `imax` is stored in `db_mx%aqu_elem`, which must be `> 0` for [`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L637) to call [`basin_aquifer_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_aquifer_output.f90#L19-L22).
