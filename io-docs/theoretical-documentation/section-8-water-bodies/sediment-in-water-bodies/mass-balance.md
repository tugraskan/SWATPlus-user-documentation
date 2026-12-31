# Water-Body Sediment Mass Balance

Over a day, suspended sediment storage changes with the incoming load, deposition, and release.

$$
M_{\text{end}} = M_{\text{start}} + M_{\text{in}} - M_{\text{settled}} - M_{\text{out}} \qquad \text{8:2.1.1}
$$

where:

- $M_{\text{end}}$ is the suspended sediment mass in the water body at the end of the day (metric tons).
- $M_{\text{start}}$ is the suspended sediment mass in the water body at the beginning of the day (metric tons).
- $M_{\text{in}}$ is the sediment mass added to the water body with inflow during the day (metric tons).
- $M_{\text{settled}}$ is the sediment mass removed from suspension by settling during the day (metric tons).
- $M_{\text{out}}$ is the sediment mass transported out of the water body with outflow during the day (metric tons).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Suspended sediment mass balance | 8:2.1.1 | Applied in steps through the shared `res_sediment` routine, at a different point in the water balance for reservoirs and wetlands; see known implementation issues below |

Reservoir and wetland sediment parameters are selected via [`sed` in `reservoir.res`](../../../introduction-1/reservoirs/reservoir.res/sed.md) (`res_dat%sed`) and [`sed` in `wetland.wet`](../../../introduction-1/wetlands/wetland.wet/sed.md) (`wet_dat%sed`), pointing to named records in [`sediment.res`](../../../introduction-1/reservoirs/sediment.res/README.md). Initial suspended sediment concentration is read from [`sed`](../../../introduction-1/initialization/om_water.ini/sed.md) in mg/L (`ppm`), with initial water volume given as a fraction of principal storage by [`vol`](../../../introduction-1/initialization/om_water.ini/vol.md) and initial particle size-class concentrations from [`sand`](../../../introduction-1/initialization/om_water.ini/sand.md), [`silt`](../../../introduction-1/initialization/om_water.ini/silt.md), [`clay`](../../../introduction-1/initialization/om_water.ini/clay.md), [`sm_ag`](../../../introduction-1/initialization/om_water.ini/sm_ag.md), [`l_ag`](../../../introduction-1/initialization/om_water.ini/l_ag.md), and [`gvl`](../../../introduction-1/initialization/om_water.ini/gvl.md) (`san`, `sil`, `cla`, `sag`, `lag`, `grv`, cleared when settling runs). [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L92-L104) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L151-L156) load these initial water records, and `res_convert_mass` in [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1285-L1306) sets `hyd1%flo = hyd1%flo * pvol` and converts `hyd1%sed` (and `san`–`grv`) to metric tons via `conc * hyd1%flo / 1000000.`.

Natural and routed inflows contribute their sediment loads. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L59) adds incoming water and sediment to reservoir storage. For linked wetlands, [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) transfers overbank channel sediment during floodplain events, and [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L283) adds incoming surface and tile run-on directly to `wet(j)`.

The water volume and release volume seen by [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64) depend on the caller:

- **Reservoirs (`rel_tbl == "d"`):** [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L128-L161) evaluates and lags `ht2%flo` and calls `res_sediment` *before* [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L199) adds precipitation or deducts release, evaporation, and seepage, so `res_sediment` uses the volume held before those losses (`res(jres)%flo`).
- **Wetlands and paddies:** [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L184-L200) deducts ponded evaporation and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L75-L193) adds precipitation and irrigation, deducts soil seepage, computes `ht2%flo` (via [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L1-L132) or [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L1-L353)), and deducts `ht2%flo` from `wet(j)%flo` before calling `res_sediment` and copying `wet(j)%sed = wbody%sed` at [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L208-L210).

`res_sediment` resets `wbody` and zeroes both storage and outflow sediment when `wbody%flo < 1.e-6` m³:

[res_sediment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L17-L24)

```fortran
      if (wbody%flo < 1.e-6) then
        ! reservoir is empty
        wbody = hz
        wbody%sed = 0. !Jaehak 2025
        ht2%sed = 0.
        sed_ppm = 1.e-6
        sil_ppm = 1.e-6
        cla_ppm = 1.e-6
```

Otherwise it computes mixed concentration, applies [settling](settling.md), and deducts [sediment outflow](sediment-outflow.md) ([`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L40-L59)). In wetlands, when initial depth was below `0.0001` m and `ht2%flo > 0.`, `wetland_control` runs a MUSLE dry-flush calculation that overwrites `wet(j)%sed`, `sedyld(j)`, and `ht2%sed`:

[wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L227-L236)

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
| End-of-day sediment mass $M_{\text{end}}$ | `wbody%sed` (`res%sed` or `wet%sed`) | Updated suspended sediment remaining after settling and outflow (metric tons) |
| Start-of-day sediment mass $M_{\text{start}}$ | `wbody%sed` at entry | Initialized via [`sed`](../../../introduction-1/initialization/om_water.ini/sed.md) and [`vol`](../../../introduction-1/initialization/om_water.ini/vol.md) in `om_water.ini` (`res_convert_mass`; metric tons) |
| Inflow sediment mass $M_{\text{in}}$ | `ht1%sed` / overbank / `hru_control` run-on | Added to `res(jres)` (`res_control`), `wet(j)` (`sd_channel_sediment3`, `hru_control`; metric tons) |
| Settled sediment mass $M_{\text{settled}}$ | Implicit reduction of `wbody%sed` | Computed via equilibrium concentration update in `res_sediment` (metric tons) |
| Outflow sediment mass $M_{\text{out}}$ | `ht2%sed` | Computed in `res_sediment` (or dry-flush MUSLE in `wetland_control`; metric tons) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Condition-table reservoirs skip the sediment step:** `res_sediment` is called only on the decision-table path, so with a `ctbl_` table sediment never settles and none leaves with releases ([`res_control.f90#L128-L166`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L128-L166)) (from source reading).
* **Reservoir sediment export is not reduced with the release:** `ht2%sed` is worked out before `ht2%flo` is limited to the available water, and is not adjusted afterward ([`res_control.f90#L161`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161), [`res_control.f90#L181-L185`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L181-L185)) (from source reading).
* **Dry-flush sediment is counted twice:** the flush sets `ht2%sed = sedyld(j)`, and later `sedyld(j) = ht2%sed + sedyld(j) * bypass` adds it to itself ([`wetland_control.f90#L233-L235`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L233-L235), [`wetland_control.f90#L253`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L253)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 applied Eq. 8:2.1.1 uniformly across ponds, wetlands, reservoirs, and potholes.
- SWAT+ retains the same conceptual daily sediment balance (Eq. 8:2.1.1), initializing stored mass from `om_water.ini` concentrations and fractional principal volume.
- SWAT+ calls the shared sediment routine before water-balance updates in reservoirs and after seepage and outflow deductions in wetlands and paddies, adding a MUSLE dry-flush calculation for initially dry field impoundments.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:2.1, Eq. 8:2.1.1, p. 534. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=563)
