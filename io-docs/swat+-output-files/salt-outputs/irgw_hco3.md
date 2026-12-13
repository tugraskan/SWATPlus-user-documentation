---
description: "Groundwater irrigation"
---

# irgw_hco3

**Code reference:** `ru_hru_saltb_d(iru)%salt(isalt)%irgw` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_module.f90#L20)).

Bicarbonate in the HRU groundwater irrigation diagnostic, converted to kg with the full HRU area. This field stays zero on the inspected revision because the irrigation salt diagnostic has no active producer. [Routing-unit calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_control.f90#L167-L168), [HRU salt inputs](../hru-salt/README.md#irrigation-deposition-applications-and-uptake)

**Unit:** kg.

See [reporting periods](routing-unit-salt-balance.md#reporting-periods) for aggregation.

[Back to schema](routing-unit-salt-balance.md).
