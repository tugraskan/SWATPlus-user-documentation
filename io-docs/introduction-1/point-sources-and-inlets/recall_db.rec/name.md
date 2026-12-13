---
description: Name of the recall database record
---

# name

**Code reference:** `recall_db(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_module.f90#L6), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recalldb_read.f90#L49)).

Name (`character(len=13)`) of the recall database record. A reservoir decision-table action can reference this value through its `file_pointer` field ([`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/dtbl_res_read.f90#L92)).
