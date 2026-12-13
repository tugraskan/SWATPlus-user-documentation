---
description: Time until failing systems gets fixed
---

# t\_fail

**Code reference:** `sep(isep)%tfail` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/septic_data_module.f90#L27)).

An active system becomes failing as the biozone gets clogged and hydraulic failure occurs. A failing system automatically turns active during the simulation and septic parameters are re-initialized to default values after the specified number of days for rehabilitation. For testing long term failure, _t\_fail_ can be increased as per the failing duration. The parameter [operation](operation.md) should be set to 2 for simulating failing conditions.
