# Sediment in Water Bodies

Reservoirs and wetland surface stores receive sediment with inflow. SWAT+ estimates a mixed suspended sediment concentration from the stored mass and water volume. Some sediment settles, and part of the remaining suspended load leaves in released water.

* [Sediment mass balance and initial storage](mass-balance.md)
* [Sediment settling and its inputs](settling.md)
* [Sediment outflow](sediment-outflow.md)

### Source Code Implementation

The [reservoir sediment selector](../../../introduction-1/reservoirs/reservoir.res/sed.md) and the [wetland sediment selector](../../../introduction-1/wetlands/wetland.wet/sed.md) both point to named records in [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md), which supply equilibrium concentration and median particle diameter (`nsed`, `d50`). Initial sediment concentration comes from [`om_water.ini`](../../../introduction-1/initialization/om_water.ini/sed.md).

In [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161-L166), [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64) runs only on the decision-table release branch (`rel_tbl == "d"`), before precipitation, release, evaporation, and seepage are updated ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L134-L205)); condition-table releases (`else` branch calling `res_rel_conds`) skip `res_sediment`:

```fortran
          call res_sediment
        else
          ictbl = res_dat(idat)%release                              !! Osvaldo
          call res_rel_conds (ictbl, res(jres)%flo, ht1%flo, 0.)
          
        endif 
```

By contrast, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L180-L210) applies seepage and deducts wetland or paddy release before calling `res_sediment`, and then runs a separate dry-flush check at [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L227-L236).
