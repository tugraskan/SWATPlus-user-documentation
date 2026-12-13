---
description: "Carbonaceous Biochemical Oxygen Demand storage in the reservoir"
---

# cbod_stor

**Code reference:** `res(j)%cbod` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L43)).

Carbonaceous biochemical oxygen demand mass in storage comes from initialization and incoming water. An allocation withdrawal can remove some of the mass, and a low-volume reset can clear the storage record. [Mass conversion](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1287-L1308), [Allocation withdrawal](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L99-L109), [Low-volume reset](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_nutrient.f90#L33-L38)

**Unit:** kg.

Storage values are snapshots on the reporting date. See [oxygen and temperature values](README.md#oxygen-and-temperature-values).

[Back to the output table](README.md).
