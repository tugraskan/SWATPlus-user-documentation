---
description: "Summed ammonium-nitrogen load across element hydrograph slots (ru_*%nh3)"
---

# nh3

**Code reference:** `hyd_output%nh3` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L39); [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L74); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)).

`nh3` represents ammonium-nitrogen mass (`kg N`, `kg N/yr` in `ru_aa`) in the shared `hyd_output` hydrograph record.

In SWAT+ `dev` (`aa4179fe`), [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L74) sets `ob(icmd)%hd(3)%nh3 = 0.` and leaves slots `2`, `4`, and `5` at `0.`, and [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448) likewise leaves `nh3` at `0.`. Consequently, `nh3` is always `0.` in routing-unit outputs fed by HRU or `hru_lte` elements (`confirmed by run (aa4179fe)`).

[Back to the output table](README.md).
