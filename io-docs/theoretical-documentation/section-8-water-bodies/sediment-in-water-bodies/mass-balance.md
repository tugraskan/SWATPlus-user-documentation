# Water-Body Sediment Mass Balance

Suspended sediment storage changes with the incoming load, deposition and release.

$$
M_{\text{end}}=M_{\text{start}}+M_{\text{in}}-M_{\text{settled}}-M_{\text{out}}
\qquad \text{8:2.1.1}
$$

where $M_{\text{start}}$ and $M_{\text{end}}$ are the suspended sediment masses at the beginning and end of the period, $M_{\text{in}}$ is the mass carried in by inflow, $M_{\text{settled}}$ is the mass removed from suspension by settling, and $M_{\text{out}}$ is the mass carried out with released water. All terms are in metric tonnes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:2.1.1 Suspended sediment mass balance | $M_{\text{end}} = M_{\text{start}} + M_{\text{in}} - M_{\text{settled}} - M_{\text{out}}$ | **Shared settling/outflow core with order/bypass caveats** (`res_sediment` uses pre-loss water volume in reservoirs and post-release volume in wetlands; skipped on reservoir `ctbl_*` branch; overridden on wetland dry flush) |

Reservoirs and wetlands initialize stored sediment from [`sed`](../../../introduction-1/initialization/om_water.ini/sed.md) in mg/L (`ppm`), with initial water volume given as a fraction of principal storage by [`vol`](../../../introduction-1/initialization/om_water.ini/vol.md). [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L92-L107) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L151-L156) load the initial water records, and `res_convert_mass` in [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1285-L1306) converts concentration to metric tonnes using `hyd1%flo * pvol`.

Natural and routed inflows contribute their sediment loads. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L59) adds incoming water and sediment to reservoir storage. For linked wetlands, [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) transfers overbank channel sediment during floodplain events, and [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L283) adds incoming surface and tile run-on directly to `wet(j)`.

The water volume and release volume seen by [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64) depend on the caller:

* **Reservoirs (`rel_tbl == "d"`):** [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L134-L161) evaluates and lags `ht2%flo` and calls `res_sediment` *before* [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L205) adds precipitation or deducts release, evaporation, and seepage, so `res_sediment` uses pre-loss volume (`res(jres)%flo`) and uncapped `ht2%flo`. Reservoirs using a `ctbl_*` condition table (`else` branch in [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L162-L165)) skip `res_sediment`.
* **Wetlands and paddies:** [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L184-L198) deducts ponded evaporation and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L75-L193) adds precipitation and irrigation, deducts soil seepage, computes `ht2%flo` (via [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L1-L132) or [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L1-L353)), and deducts `ht2%flo` from `wet(j)%flo` before calling `res_sediment` at [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L208).

[`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L17-L25) resets `wbody` and zeroes both storage and outflow sediment when `wbody%flo < 1.e-6` m³:

```fortran
      if (wbody%flo < 1.e-6) then
        ! reservoir is empty
        wbody = hz
        wbody%sed = 0. !Jaehak 2025
        ht2%sed = 0.
        sed_ppm = 1.e-6
        sil_ppm = 1.e-6
        cla_ppm = 1.e-6
      else
```

Otherwise it computes mixed concentration, applies [settling](settling.md), and deducts [sediment outflow](sediment-outflow.md) ([`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L40-L59)). In wetlands, when initial depth was below `0.0001` m and `ht2%flo > 0.`, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L227-L236) runs a MUSLE dry-flush calculation that overwrites `wet(j)%sed`, `sedyld(j)`, and `ht2%sed` (and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L253) adds `ht2%sed + sedyld(j)`):

```fortran
      ! calculate sediment/nutrient yield when wetlands are flushed 
      if (dep_init<0.0001 .and. ht2%flo>0.) then 
        call ero_cfactor 
        qp_cms = bsn_prm%prf / 6578.6 * hru(j)%area_ha * surfq(j) / tconc(j) / 35.3
        cklsp(j) = usle_cfac(j) * hru(j)%lumv%usle_mult
        wet(j)%sed = (10. * surfq(j) * qp_cms * hru(j)%area_ha) ** .56 * cklsp(j) !tons
        sedyld(j) = wet(j)%sed * ht2%flo / (wet(j)%flo + ht2%flo)
        wet(j)%sed = max(0., wet(j)%sed - sedyld(j)) !tons
        ht2%sed = sedyld(j) !tons sediment yield
      endif  
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| End-of-step sediment mass $M_{\text{end}}$ | `wbody%sed` (`res%sed` or `wet%sed`) | Updated suspended sediment remaining after settling and outflow (t) |
| Initial / start-of-step mass $M_{\text{start}}$ | `wbody%sed` at entry | Initialized via [`sed`](../../../introduction-1/initialization/om_water.ini/sed.md) and [`vol`](../../../introduction-1/initialization/om_water.ini/vol.md) in `om_water.ini` (`res_convert_mass`; t) |
| Initial size-class concentrations | `san`, `sil`, `cla`, `sag`, `lag`, `grv` | [`sand`](../../../introduction-1/initialization/om_water.ini/sand.md), [`silt`](../../../introduction-1/initialization/om_water.ini/silt.md), [`clay`](../../../introduction-1/initialization/om_water.ini/clay.md), [`sm_ag`](../../../introduction-1/initialization/om_water.ini/sm_ag.md), [`l_ag`](../../../introduction-1/initialization/om_water.ini/l_ag.md), [`gvl`](../../../introduction-1/initialization/om_water.ini/gvl.md) (mg/L, cleared when settling runs) |
| Inflow sediment load $M_{\text{in}}$ | `ht1%sed` / overbank / `hru_control` run-on | Added to `res(jres)` (`res_control`), `wet(j)` (`sd_channel_sediment3`, `hru_control`; t) |
| Settled sediment mass $M_{\text{settled}}$ | Implicit reduction of `wbody%sed` | Computed via equilibrium concentration update in `res_sediment` (t) |
| Outflow sediment mass $M_{\text{out}}$ | `ht2%sed` | Computed in `res_sediment` (or dry-flush MUSLE in `wetland_control`; t) |
| Sediment parameter selector | `res_dat%sed`, `wet_dat%sed` | [`sed` in `reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/sed.md) or [`sed` in `wetland.wet`](../../../introduction-1/wetlands/wetland.wet/sed.md) -> [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md) |
