---
description: "Stored carbonaceous biochemical oxygen demand"
---

# cbod_stor

**Code reference:** `wet(j)%cbod` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L43)).

Carbonaceous biochemical oxygen demand mass in the storage hydrograph comes from initialization and inflow. A low remaining water volume can clear it. [Initialization conversion](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1287-L1308), [Low-volume reset](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_sediment.f90#L17-L24)

**Unit:** kg.

See [oxygen and temperature values](README.md#oxygen-and-temperature-values) and [reporting periods](README.md#how-to-read-the-reporting-periods).

[Back to the output table](README.md).
