# Actual Yield

The harvest index predicted with equation 5:2.4.1 is affected by water deficit. This page describes the effect. Two settings that change the yield at harvest are described separately:

- [Harvest Index Override](harvest-index-override.md)
- [Harvest Efficiency](harvest-efficiency.md)

### Water Deficit

The harvest index is reduced by water deficit using the relationship:

$$HI_{\text{act}} = \left(HI - HI_{\min}\right)\,\frac{\gamma_{wu}}{\gamma_{wu} + \exp\!\left(6.13 - 0.0883\,\gamma_{wu}\right)} + HI_{\min} \qquad \text{5:3.3.1}$$

where:

- $HI_{\text{act}}$ is the actual harvest index.
- $HI$ is the potential harvest index on the day, calculated with equation 5:2.4.1.
- $HI_{\min}$ is the harvest index under drought conditions, the minimum allowed for the plant.
- $\gamma_{wu}$ is the water deficiency factor.

The water deficiency factor is calculated:

$$\gamma_{wu} = 100\,\frac{\sum_{i=1}^{m} E_a}{\sum_{i=1}^{m} E_o} \qquad \text{5:3.3.2}$$

where:

- $\gamma_{wu}$ is the water deficiency factor.
- $E_a$ is the actual plant transpiration on a given day (mm H<sub>2</sub>O).
- $E_o$ is the potential evapotranspiration on a given day (mm H<sub>2</sub>O).
- $i$ is a day after the plant has passed half of its potential heat units.
- $m$ is the number of such days so far.

SWAT+ applies the adjustment every day during the second half of the season, and adds each day's change to the harvest index used to build the yield. See [Crop Yield](../../optimal-growth/crop-yield.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Water deficit effect | 5:3.3.1 | Applied daily; the minimum differs for HRUs; see known implementation issues below |
| Water deficiency factor | 5:3.3.2 | Plant transpiration from half of potential heat units; see known implementation issues below |

The calculation for HRUs is in [`pl_seed_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L35-L49):

```fortran
      if (pcom(j)%plcur(ipl)%phuacc > 0.5) then  ! .and. pcom(j)%plcur(ipl)%phuacc < pldb(idp)%dlai) then
        pcom(j)%plg(ipl)%plet = pcom(j)%plg(ipl)%plet + ep_day !+ es_day
        pcom(j)%plg(ipl)%plpet = pcom(j)%plg(ipl)%plpet + pet_day

        !! adjust harvest index for water stress
        if (pcom(j)%plg(ipl)%plpet > 1.e-6) then
          etr = 100. * pcom(j)%plg(ipl)%plet / pcom(j)%plg(ipl)%plpet
          ajhi_min = ajhi / 2.
          ajhi = (ajhi - ajhi_min) * (etr / (etr + Exp(6.13 - .0883 * etr))) + ajhi_min
          if (ajhi >  pldb(idp)%hvsti) then
            ajhi = pldb(idp)%hvsti
          end if
        else
          etr = 1.
        end if
```

The simplified HRUs (`hru-lte`) use the plant's `harv_idx_ws` as the minimum, with total actual evapotranspiration, [at the end of the season](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L809-L816).

The coefficient 0.0883 is the one in the code. TR-406 prints 0.883 in equation 5:3.3.1.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HI_{\text{act}}$, $HI$ | `ajhi` after and before the adjustment | Calculated in `pl_seed_gro` |
| $HI_{\min}$ | `ajhi_min` | Half of `ajhi` |
| $\gamma_{wu}$ | `etr` | Calculated in `pl_seed_gro` |
| $E_a$, $\sum E_a$ | `ep_day`, `pcom(j)%plg(ipl)%plet` | Plant transpiration |
| $E_o$, $\sum E_o$ | `pet_day`, `pcom(j)%plg(ipl)%plpet` | Potential evapotranspiration |
| $i$, $m$ | Days with `phuacc > 0.5` | Accumulated heat units |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Minimum harvest index:** HRUs use half of the potential harvest index as $HI_{\min}$, not the plant's [harv\_idx\_ws](../../../../introduction-1/databases/plants.plt/harv_idx_ws.md). The plant value is compared with the stored index only at grain harvest ([`mgt_harvgrain.f90#L43`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L43)), which does not change the yield (from source reading).
* **Unused adjustments:** A further water factor and a high-temperature factor are calculated but not applied ([`pl_seed_gro.f90#L58-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L58-L73)) (from source reading).
* **Sums between seasons:** The transpiration and evapotranspiration sums are reset when a plant is planted ([`mgt_plantop.f90#L57-L58`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_plantop.f90#L57-L58)) or killed, not after a harvest or at a new season. For perennials they can cover several seasons (from source reading).
* **Mixed communities:** $E_a$ is the combined transpiration of all the plants in the HRU ([`pl_seed_gro.f90#L35-L37`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L35-L37)), so plants in a community share one water factor basis (from source reading).

</details>

### Changes from SWAT 2009

- The adjustment is made each day during the second half of the season, instead of once at harvest.
- The water deficiency factor uses plant transpiration, instead of actual evapotranspiration, and starts at half of the potential heat units.
- The SWAT 2009 input WSYF, the drought harvest index from the plant database, corresponds to [harv\_idx\_ws](../../../../introduction-1/databases/plants.plt/harv_idx_ws.md) in `plants.plt`.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.3, equations 5:3.3.1–5:3.3.2, p. 351. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=377)
