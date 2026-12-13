---
description: "Names of the other constituents, in a fixed order"
---

# cs

**Code reference:** `cs_db%cs` ([`declaration`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constituent_mass_module.f90#L28), [`read`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constit_db_read.f90#L63-L65)).

Enter the three names in this order: selenate, selenite, boron (for example `seo4 seo3 boron`).

SWAT+ identifies each one by its position, not its name ([`cs_sorb_hru.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_sorb_hru.f90#L73-L75)). The entered names are used to label solutes in groundwater (gwflow) solute transport ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1660-L1665)). Gwflow looks for a file literally named `constituents.cs` before including salts and these constituents, even if file.cio names another file ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1648-L1649)).
