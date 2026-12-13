---
description: Temperature
---

# tmp

**Code reference:** `om_init_water(ichi)%temp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L51)).

Initial water temperature (`deg C`, default `0`). Both [`res_convert_mass`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1287-L1308) and [`hyd_convert_conc_to_mass`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1238-L1260) leave `temp` unmodified.

For SWAT-DEG channels, `tot_stor(ich)%temp` is copied to `ch_stor(ich)%temp` in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_hydsed_init.f90#L236-L241) and used in channel pesticide routing ([`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_rtpest.f90#L63-L65)) until updated by channel temperature simulation ([`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_temp.f90#L465)). In SWAT+ dev (`9ad57fee`), GWFlow channel heat exchange uses the inflow temperature `ht1%temp` instead of `ch_stor%temp` ([`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_channel_exch.f90#L111-L139)), and `res%temp` and `wet%temp` are not subsequently read in simulation calculations.
