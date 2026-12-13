---
description: "Monthly precipitation concentration in mg/L"
---

# rfmo(imo)

**Code reference:** `atmodep_cs(iadep)%cs(ics)%rfmo(imo)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/climate_module.f90#L226)).

Concentration in rainfall in mg/L for the indicated period. The model applies $0.01CP$ in kg/ha each day, where $C$ is the current period concentration and $P$ is daily precipitation in mm. See [cs_rain.f90](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_rain.f90#L42-L82).
