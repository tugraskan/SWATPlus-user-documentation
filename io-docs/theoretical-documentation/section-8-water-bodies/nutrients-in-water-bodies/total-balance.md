# Total Balance

Over a daily time step, each nutrient pool in a completely mixed water body changes with inflow, settling removal, seepage loss (in wetlands and paddies), and outflow export:

$$
M_{\text{end}} = M_{\text{start}} + M_{\text{in}} - M_{\text{settled}} - M_{\text{seep}} - M_{\text{out}} \qquad \text{8:3.2.1}
$$

where:

- $M_{\text{end}}$ is the nutrient mass stored in the water body at the end of the day ($\text{kg}$).
- $M_{\text{start}}$ is the nutrient mass stored in the water body at the beginning of the day ($\text{kg}$).
- $M_{\text{in}}$ is the nutrient mass entering the water body during the day ($\text{kg}$).
- $M_{\text{settled}}$ is the nutrient mass removed from the water column by [settling](nutrient-transformations.md) during the day ($\text{kg}$).
- $M_{\text{seep}}$ is the nutrient mass transferred into the underlying soil by seepage during the day ($\text{kg}$; zero for reservoirs).
- $M_{\text{out}}$ is the nutrient mass exported from the water body with outflow during the day ($\text{kg}$).

After settling and chlorophyll updates leave post-settling storage $M_{\text{after}}$ in the water column, SWAT+ partitions outgoing nutrient mass in proportion to the ratio of daily outflow volume to total post-balance plus outflow water volume:

$$
M_{\text{out}} = M_{\text{after}}\,\frac{V_{\text{out}}}{V + V_{\text{out}}} \qquad \text{8:3.2.2}
$$

where:

- $M_{\text{out}}$ is the nutrient mass transported out of the water body with outflow during the day ($\text{kg}$), evaluated identically for nitrate, organic nitrogen, sediment-bound phosphorus, soluble phosphorus, chlorophyll-a, ammonium, and nitrite.
- $M_{\text{after}}$ is the nutrient mass remaining in the water body after settling and before outflow partitioning ($\text{kg}$).
- $V_{\text{out}}$ is the daily outflow water volume ($\text{m}^3$).
- $V$ is the remaining post-water-balance stored water volume ($\text{m}^3$).

The exported mass $M_{\text{out}}$ is then subtracted from $M_{\text{after}}$ to obtain end-of-day storage $M_{\text{end}}$.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily water-body nutrient balance | 8:3.2.1 | Sequential daily steps across `res_control` or `wetland_control` and `res_nutrient` (wetland seepage runs before `res_nutrient`); see known implementation issues below |
| Proportional outflow partitioning | 8:3.2.2 | Guarded in `res_nutrient` (`flo_tot > 1.e-6`, `abs(ht2%flo) >= 1.e-6`, and `1.e-30` denormal guards; remaining storage floored at `0.`) |

Before `res_nutrient` runs, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L59) adds incoming `ht1` nutrients to `res(jres)` and completes the daily water balance before calling `res_nutrient(iob)` at [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L214). For wetlands and paddies, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L283) and [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) add run-on and overbank loads, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L81) adds irrigation `no3`, and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L142-L165) transfers `seep_rto = seep / (seep + flo)` of `no3`, `nh3`, `orgn`, `solp`, and `sedp` into HRU soil layer 1 before calling `res_nutrient(j)` at [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L213). Afterward, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L262-L268) maps `ht2` exports of `orgn`, `sedp`, `no3`, and `solp` into HRU surface-runoff yields.

When stored volume drops below `1.e-6` m³, `res_nutrient` zeroes the entire water body record (`wbody = resz`) and exits:

[res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L33-L38)

```fortran
      !! if reservoir volume less than 1 m^3, set all nutrient levels to
      !! zero and perform no nutrient calculations
      if (wbody%flo < 1.e-6) then
        wbody = resz
        return
      end if
```

Before concentration divides, nutrient masses below `1.e-30` kg are snapped to `0.` to prevent floating-point underflow traps:

[res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L50-L56)

```fortran
      if (wbody%orgn < 1.e-30) wbody%orgn = 0.
      if (wbody%sedp < 1.e-30) wbody%sedp = 0.
      if (wbody%solp < 1.e-30) wbody%solp = 0.
      if (wbody%no3  < 1.e-30) wbody%no3  = 0.
      if (wbody%nh3  < 1.e-30) wbody%nh3  = 0.
      if (wbody%no2  < 1.e-30) wbody%no2  = 0.
      if (wbody%chla < 1.e-30) wbody%chla = 0.
```

After settling, chlorophyll updates, and a non-negativity check ([`res_nutrient.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L111-L117)), the outflow fraction `rto = ht2%flo / (wbody%flo + ht2%flo)` (gated at `1.e-6` m³) transfers `rto * wbody%<nutrient>` to outgoing hydrograph `ht2` and subtracts `ht2` from `wbody`:

[res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L124-L146)

```fortran
      flo_tot = wbody%flo + ht2%flo
      if (flo_tot > 1.e-6 .and. abs(ht2%flo) >= 1.e-6) then
        rto = ht2%flo / flo_tot
        ht2%no3 = 0.;  if (abs(wbody%no3)  >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%no3  = wbody%no3  * rto
        ht2%orgn = 0.; if (abs(wbody%orgn) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%orgn = wbody%orgn * rto
        ht2%sedp = 0.; if (abs(wbody%sedp) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%sedp = wbody%sedp * rto
        ht2%solp = 0.; if (abs(wbody%solp) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%solp = wbody%solp * rto
        ht2%chla = 0.; if (abs(wbody%chla) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%chla = wbody%chla * rto
        ht2%nh3 = 0.;  if (abs(wbody%nh3)  >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%nh3  = wbody%nh3  * rto
        ht2%no2 = 0.;  if (abs(wbody%no2)  >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%no2  = wbody%no2  * rto
      else
        ht2%no3 = 0.; ht2%orgn = 0.; ht2%sedp = 0.; ht2%solp = 0.
        ht2%chla = 0.; ht2%nh3 = 0.; ht2%no2 = 0.
      end if

      !! remove nutrients leaving reservoir
      wbody%no3 = max(0.,wbody%no3 - ht2%no3) !No less than zero, Jaehak 2024
      wbody%orgn = max(0.,wbody%orgn - ht2%orgn)
      wbody%sedp = max(0.,wbody%sedp - ht2%sedp)
      wbody%solp = max(0.,wbody%solp - ht2%solp)
      wbody%chla = max(0.,wbody%chla - ht2%chla)
      wbody%nh3 = max(0.,wbody%nh3 - ht2%nh3)
      wbody%no2 = max(0.,wbody%no2 - ht2%no2)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| End-of-day nutrient mass $M_{\text{end}}$ | `wbody%no3`, `orgn`, `sedp`, `solp`, `chla`, `nh3`, `no2` | Updated storage after subtracting `ht2` in `res_nutrient` (kg) |
| Start-of-day nutrient mass $M_{\text{start}}$ | `res(jres)` or `wet(j)` at day entry | Carried from previous day or initialized from [`om_water.ini`](../../../introduction-1/initialization/om_water.ini/README.md) (kg) |
| Inflow nutrient mass $M_{\text{in}}$ | `ht1`, overbank, `hru_control` run-on, irrigation `no3` | Added in `res_control`, `sd_channel_sediment3`, `hru_control`, and `wetland_control` (kg) |
| Settled nutrient mass $M_{\text{settled}}$ | Implicit reduction of `wbody` pools | Computed in [Nutrient Transformations](nutrient-transformations.md) (kg) |
| Seepage nutrient loss $M_{\text{seep}}$ | `wet_seep_day(j)%no3`, `nh3`, `orgn`, `solp`, `sedp` | Transferred to HRU topsoil in `wetland_control` (`0.` for reservoirs; kg) |
| Post-settling nutrient mass $M_{\text{after}}$ | `wbody` pools before outflow block | Remaining storage after settling and `max(..., 0.0)` floor in `res_nutrient` (kg) |
| Outflow nutrient mass $M_{\text{out}}$ | `ht2%no3`, `orgn`, `sedp`, `solp`, `chla`, `nh3`, `no2` | Computed as `wbody * rto` in `res_nutrient` (kg) |
| Post-balance stored volume $V$ | `wbody%flo` | Reservoir or wetland water volume at `res_nutrient` entry ($\text{m}^3$) |
| Outflow water volume $V_{\text{out}}$ | `ht2%flo` | Daily release volume ([Reservoir Outflow](../impoundment-water-routing/reservoirs/outflow/README.md) or [Wetland Outflow](../impoundment-water-routing/ponds-wetlands/outflow/README.md); $\text{m}^3$) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **An emptied water body loses its nutrients:** when storage is below `1.e-6` m³ after the water balance, `wbody = resz` deletes the stored nutrient mass, and none is exported with that day's outflow ([`res_nutrient.f90#L33-L38`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L33-L38)) (from source reading).
* **Wetland ammonium and nitrite do not reach surface runoff:** `ht2%nh3` and `ht2%no2` leave the wetland, but the lines that would add them to the HRU runoff are commented out ([`wetland_control.f90#L262-L266`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L262-L266)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 summarized the water-body nutrient balance as a continuous steady-volume ODE with area-based settling ($V\,dc/dt = W(t) - Q\,c - v\,c\,A_s$, formerly Eq. 8:3.2.1).
- SWAT+ evaluates sequential discrete daily updates—inflow, wetland nutrient seepage to soil, concentration-excess settling, and proportional outflow partitioning (`ht2%flo / (wbody%flo + ht2%flo)`)—with empty-volume (`< 1.e-6` m³) and denormal (`< 1.e-30` kg) guards.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:3.2, Eq. 8:3.2.1, p. 544. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=573)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
