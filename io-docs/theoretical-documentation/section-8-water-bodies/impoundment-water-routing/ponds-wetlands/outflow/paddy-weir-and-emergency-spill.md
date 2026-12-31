# Paddy Weir and Emergency Spill

A bunded rice field can retain a shallow layer of water for crop growth. Water above its outlet crest drains through the weir. Raising the crest retains more water for a given field area. Lowering it increases the head and can drain the field more quickly. For non-paddy ponds and wetlands governed by release rules, see [Wetland Outflow](wetland-outflow.md).

The paddy is treated as flat with a fixed water surface equal to the area of its hydrologic response unit. Ponded depth is the stored volume divided by that area, expressed in square meters. Head is the part of that depth above the outlet crest.

$$
h=\max\!\left(0,\frac{V}{10000A}-z_{\text{c}}\right) \qquad \text{8:1.2.20}
$$

where:

- $h$ is head above the crest ($\text{m}$).
- $V$ is ponded storage ($\text{m}^3$).
- $A$ is the positive paddy area ($\text{ha}$).
- $z_{\text{c}}$ is crest height above the field bed ($\text{m}$).
- $10000$ converts hectares to square meters.

If the weir is active and there is positive head at the start of release, any storage above emergency capacity spills first.

$$
V_{\text{spill}}=\max(0,V_{\text{start}}-V_{\text{em}}) \qquad \text{8:1.2.21}
$$

where:

- $V_{\text{spill}}$ is emergency spill volume ($\text{m}^3$).
- $V_{\text{start}}$ is storage at the start of release ($\text{m}^3$).
- $V_{\text{em}}$ is emergency storage ($\text{m}^3$).

After emergency spill, the remaining storage determines the head for the first hourly calculation. For a positive head exponent, runoff over a wider crest or under a larger head gives a higher instantaneous flow. The area multiplier is empirical and uses the numerical field area in hectares.

$$
q= (0.45 A) C_d W h^k \qquad \text{8:1.2.22}
$$

where:

- $q$ is instantaneous weir discharge ($\text{m}^3\,\text{s}^{-1}$).
- $A$ is the paddy area entered numerically in hectares so that $0.45 A$ is a dimensionless multiplier.
- $C_d$ is the discharge coefficient with effective units $\text{m}^{2-k}\,\text{s}^{-1}$.
- $W$ is the crest width ($\text{m}$).
- $h$ is head above the crest ($\text{m}$).
- $k$ is the dimensionless head exponent.

An hourly release is limited to the volume above the crest. The storage and head fall after each hourly deduction, so the next hour begins with a lower discharge when water was released. The daily outlet volume is the emergency spill plus the sum of up to 24 hourly releases.

$$
V_{\text{hour}}=3600q \qquad \text{8:1.2.23}
$$

where:

- $V_{\text{hour}}$ is the hourly release ($\text{m}^3$).
- $q$ is discharge at the start of the hour ($\text{m}^3\,\text{s}^{-1}$).
- $3600$ converts discharge to an hourly volume.

The hourly release cannot exceed the water above the crest.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Head above weir crest | 8:1.2.20 | Direct in `wetland_control` (`dep`) and `res_weir_release` (`hgt_above`) |
| Emergency spillway discharge | 8:1.2.21 | Gated in `res_weir_release` (requires `hgt_above > 0`, `iweir > 0`, and `vol > evol_m3`) |
| Instantaneous weir discharge | 8:1.2.22 | Direct in `res_weir_release` (uses `wbody_wb%area_ha * 0.45`; only the hourly branch runs); see known implementation issues below |
| Hourly weir drawdown step | 8:1.2.23 | Direct in `res_weir_release` (`ic = 1, 24` hourly loop, each release limited to the water above the crest, with `0.001` m³ / `0.0001` m early exit) |

After adding precipitation and applied irrigation and accounting for seepage, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L81) and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L130-L182) pass storage-derived depth, `wet_ob(j)%weir_hgt`, and `wet_ob(j)%evol` to `res_weir_release` when `wet_dat_c(ires)%hyd == "paddy"` ([hyd](../../../../../introduction-1/wetlands/wetland.wet/hyd.md)); paddy wetted area stays equal to full HRU area ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83-L105)).

[`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L39) fixes `nstep = 1` regardless of `time%step`, so only the hourly branch runs. Requiring `hgt_above > 0 .and. iweir > 0`, excess above `evol_m3` spills first and remaining `vol_above` above the crest is set:

[res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L69-L79)

```fortran
        !! calculate weir discharge from scheduled management
        if (hgt_above > 0 .and. iweir > 0) then
          !emergency spillway discharge Jaehak 2023
          if (vol>evol_m3) then
            ht2%flo = ht2%flo + (wbody%flo - evol_m3)
            ht2%flo = max(0.,ht2%flo)
            vol = evol_m3
            res_h = vol / wsa1 !m
            hgt_above = max(0.,res_h - weir_hgt)  !m
          endif
          vol_above = hgt_above * wsa1 !m3
```

Up to 24 hourly substeps are then integrated, reducing `vol` and `hgt_above` after each hour and stopping early once `vol_above <= 0.001` m³ or `hgt_above <= 0.0001` m:

[res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L101-L123)

```fortran
            do ic = 1, 24
            !---------------------------------------------------------------------------------------------------------------
              qout = (wbody_wb%area_ha*0.45) * res_weir(iweir)%c * res_weir(iweir)%w * hgt_above ** res_weir(iweir)%k !m3/s
              qout = 3600. * qout !m3
            !---------------------------------------------------------------------------------------------------------------
              if (qout > vol_above) then
                ht2%flo = ht2%flo + vol_above !weir discharge volume for the day, m3
                vol = vol - vol_above
                vol_above = 0.
              else
                ht2%flo = ht2%flo + qout
                vol = vol - qout
                vol_above = vol_above - qout
              end if

              if (wsa1 > 1.e-6) then
                res_h = vol / wsa1 !m
              else
                res_h = 0.
              end if
              hgt_above = max(0.,res_h - weir_hgt)  !m Jaehak 2022
              if (vol_above<=0.001.or.hgt_above<=0.0001) exit
            end do
```

The wetland object starts with `iweir = 1` ([`reservoir_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L52-L62)). At initialization ([`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L149)), when a `weir.res` record is present ([`res_read_weir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_weir.f90#L23-L55)), row 1 overrides `weir_hgt` and `pvol` (with a `1.2` floor on `evol`); without a `weir.res` record, `weir_hgt` uses `pdep / 1000.`. A scheduled `weir` operation ([`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L25-L33), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523)) updates crest from `op3` (mm), sets `pvol` (with `1.1` floor on `evol`), and selects the `res_weir` row matching `op_char` ([op_data1](../../../../../introduction-1/landuse-and-management/management.sch/op_data1.md)); [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L939-L949) also supports `weir_height` on `wet`. Any trailing `WEIR` token ([weir](../../../../../introduction-1/wetlands/wetland.wet/weir.md)) in `wetland.wet` is unread ([`wet_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L62-L68), [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L5-L14)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Head above crest $h$ | `hgt_above` | `max(0., dep - weir_hgt)` updated each hour in `res_weir_release` (m) |
| Standing volume $V, V_{\text{start}}$ | `vol` (`wbody%flo`), `wet(j)%flo` | Active ponded storage entering outlet routing ($\text{m}^3$) |
| Paddy area $A$ | `wbody_wb%area_ha` (`hru(j)%area_ha`) | Full HRU area (`10000.` m²/ha conversion via `wsa1` in `res_weir_release`; ha) |
| Crest height $z_{\text{c}}$ | `wet_ob(j)%weir_hgt` | [height](../../../../../introduction-1/reservoirs/weir.res/vel_co.md) in `weir.res` or [dp_ps](../../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md)/`1000.`, updated by [op_data3](../../../../../introduction-1/landuse-and-management/management.sch/op_data3.md) (m) |
| Emergency spill $V_{\text{spill}}$ | `wbody%flo - evol_m3` | Added to `ht2%flo` when `vol > evol_m3` in `res_weir_release` ($\text{m}^3$) |
| Emergency storage $V_{\text{em}}$ | `wet_ob(j)%evol` (`evol_m3`) | [dp_es](../../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) (floored to `1.2` or `1.1 * pvol` on weir init/schedule; $\text{m}^3$) |
| Instantaneous / hourly discharge $q, V_{\text{hour}}$ | `qout`, `ht2%flo` increment | Hourly loop `do ic = 1, 24` in `res_weir_release` ($\text{m}^3\,\text{s}^{-1}$, $\text{m}^3$) |
| Weir rating parameters $C_d, W, k$ | `res_weir(iweir)%c`, `%w`, `%k` | [linear_c](../../../../../introduction-1/reservoirs/weir.res/disch_co.md), [width](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md), [exp_k](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **An empty weir.res is still read:** the wetland weir number defaults to `1`, so a paddy with no `weir.res` rows reads `res_weir(1)`, which does not exist ([`res_weir_release.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L40), [`res_weir_release.f90#L103`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L103)) (from source reading).
* **The hydrology record is looked up by the wrong number:** `wet_hyd(ihyd)` uses the `hydrology.wet` row number, but `wet_hyd` is filled by HRU number. A row number above the HRU count reads past the array ([`res_weir_release.f90#L43-L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L43-L49), [`wet_initial.f90#L80-L82`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L80-L82)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 did not include a dedicated bunded paddy weir routine.
- SWAT+ adds a head-dependent weir rating integrated hourly, with emergency spill above emergency storage and a crest height adjustable by scheduled management or decision-table actions.

### Related literature

- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
- U.S. Bureau of Reclamation. *Water Measurement Manual*, chapter 2, section 13. Rectangular broad-crested weir relation (the area multiplier and adjustable head exponent above are SWAT+ implementation choices). [Manual](https://www.usbr.gov/tsc/techreferences/mands/wmm/chap02_13.html)
