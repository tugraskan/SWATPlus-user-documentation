---
description: "Summed nitrite-nitrogen load across element hydrograph slots (ru_*%no2)"
---

# no2

**Code reference:** `hyd_output%no2` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L40); [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L75); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`no2` represents nitrite-nitrogen mass (`kg N`, `kg N/yr` in `ru_aa`) in the shared `hyd_output` hydrograph record.

In SWAT+ `dev` (`aa4179fe`), [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L75) sets `ob(icmd)%hd(3)%no2 = 0.` and leaves slots `2`, `4`, and `5` at `0.`, and [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448) likewise leaves `no2` at `0.`. Consequently, `no2` is always `0.` in routing-unit outputs fed by HRU or `hru_lte` elements (`confirmed by run (aa4179fe)`).

[Back to the output table](README.md).
