---
description: "Summed detached gravel load across element hydrograph slots (ru_*%grv)"
---

# grv

**Code reference:** `hyd_output%grv` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L48); [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L48-L88); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`grv` represents detached gravel sediment mass (`metric tons`, printed under header `tons`; `t/yr` in `ru_aa`) in the shared `hyd_output` hydrograph record.

In SWAT+ `dev` (`aa4179fe`), neither [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L48-L88) nor [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448) assigns `%grv`, so all HRU and `hru_lte` hydrograph slots keep the zero initialization from `hz`. Consequently, `grv` is always `0.` in routing-unit outputs (`confirmed by run (aa4179fe)`).

[Back to the output table](README.md).
