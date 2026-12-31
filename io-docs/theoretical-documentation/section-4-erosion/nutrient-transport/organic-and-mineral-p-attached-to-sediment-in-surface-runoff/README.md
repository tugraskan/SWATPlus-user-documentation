# Organic & Mineral P Attached to Sediment in Surface Runoff

Organic and mineral phosphorus attached to soil particles may be transported by surface runoff to the main channel. This form of phosphorus is associated with the sediment loading from the HRU, and changes in sediment loading will be reflected in the loading of these forms of phosphorus. The amount of phosphorus transported with sediment to the stream is calculated with a loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978):

$$sedP_{\text{surf}} = 0.001\,conc_{\text{sedP}}\,\frac{sed}{\text{area}_{\text{hru}}}\,\varepsilon_{\text{P:sed}} \qquad \text{4:2.4.1}$$

where:

* $sedP_{\text{surf}}$ is the amount of phosphorus transported with sediment to the main channel in surface runoff (kg P/ha),
* $conc_{\text{sedP}}$ is the concentration of phosphorus attached to sediment in the top 10 mm (g P/metric ton soil),
* $sed$ is the sediment yield on a given day (metric tons),
* $\text{area}_{\text{hru}}$ is the HRU area (ha), and
* $\varepsilon_{\text{P:sed}}$ is the phosphorus [enrichment ratio](enrichment-ratio.md) (dimensionless).

The concentration of phosphorus attached to sediment in the soil surface layer is calculated:

$$conc_{\text{sedP}} = 100\,\frac{minP_{\text{act},1} + minP_{\text{sta},1} + orgP_{\text{hum},1} + orgP_{\text{man},1}}{\rho_b\,depth_1} \qquad \text{4:2.4.2}$$

where:

* $conc_{\text{sedP}}$ is the concentration of phosphorus attached to sediment in the top 10 mm (g P/metric ton soil),
* $minP_{\text{act},1}$ is the amount of phosphorus in the active mineral pool in the top 10 mm (kg P/ha),
* $minP_{\text{sta},1}$ is the amount of phosphorus in the stable mineral pool in the top 10 mm (kg P/ha),
* $orgP_{\text{hum},1}$ is the amount of phosphorus in the stable humus pool in the top 10 mm (kg P/ha),
* $orgP_{\text{man},1}$ is the amount of phosphorus in the manure pool in the top 10 mm (kg P/ha),
* $\rho_b$ is the bulk density of the first soil layer ($\text{Mg/m}^{3}$), and
* $depth_1$ is the depth of the soil surface layer (mm).

The manure pool is used only with the [dynamic carbon model](../../../section-3-nutrients-pesticides/carbon/README.md). The phosphorus transported is divided into organic, active mineral, and stable mineral phosphorus, and each part is removed from its soil pool.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Phosphorus attached to sediment | 4:2.4.1 | Direct. |
| Concentration of phosphorus attached to sediment | 4:2.4.2 | Modified from SWAT 2009. The fresh organic pool is left out and a manure pool is added; see known implementation issues below. |

This calculation runs on days with [surface runoff and rain or snowmelt](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L538), after sediment yield is calculated. It first adds up the phosphorus pools and finds the share of each form:

[`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L64)

```fortran
        sedp_attach = soil1(j)%hsta(1)%p + soil1(j)%man(1)%p + soil1(j)%man(1)%p + soil1(j)%mp(1)%sta + soil1(j)%mp(1)%act
        if (sedp_attach > 1.e-9) then
          fr_orgp = (soil1(j)%hsta(1)%p + soil1(j)%man(1)%p  + soil1(j)%man(1)%p) / sedp_attach
          fr_actmin = soil1(j)%mp(1)%sta / sedp_attach
          fr_stamin = soil1(j)%mp(1)%act / sedp_attach
        end if

        !! kg/ha = t/m3 * mm * 10,000 m2/ha * m/1000 mm * 1000 kg/t
        wt1 = 10000. * soil(j)%phys(1)%bd * soil(j)%phys(1)%d
```

It then calculates the total load, divides it, and reduces the mineral pools. Neither mineral form can lose more phosphorus than its pool contains:

[`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L72-L83)

```fortran
        frac = sedp_attach * er / wt1
        !! kg/ha = t / ha * 1000. kg/t
        sedp = 1000. * frac * sedyld(j) / hru(j)%area_ha

        if (sedp > 1.e-9) then
          sedorgp(j) = sedp * fr_orgp
          sedminpa(j) = sedp * fr_actmin
          sedminpa(j) = amin1 (sedminpa(j), soil1(j)%mp(1)%act)
          soil1(j)%mp(1)%act = soil1(j)%mp(1)%act - sedminpa(j)
          sedminps(j) = sedp * fr_stamin
          sedminps(j) = amin1 (sedminps(j), soil1(j)%mp(1)%sta)
          soil1(j)%mp(1)%sta = soil1(j)%mp(1)%sta - sedminps(j)
```

The organic part is [removed](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L85-L98) from the humus and manure pools in proportion to their size.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sedP_{\text{surf}}$ | `sedp`, divided into `sedorgp(j)`, `sedminpa(j)`, and `sedminps(j)` | Calculated from the equation above |
| $conc_{\text{sedP}}$ | Combined with the enrichment ratio in `frac` | Calculated from the equation above |
| $sed$ | `sedyld(j)` | Calculated daily; see [Sediment](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Input: [area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` |
| $\varepsilon_{\text{P:sed}}$ | `er` | Input: [orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in `hydrology.hyd` if greater than 0.001; otherwise [calculated](enrichment-ratio.md) |
| $minP_{\text{act},1}$, $minP_{\text{sta},1}$ | `soil1(j)%mp(1)%act`, `soil1(j)%mp(1)%sta` | Tracked daily; see [Phosphorus](../../../section-3-nutrients-pesticides/phosphorus/README.md) |
| $orgP_{\text{hum},1}$ | `soil1(j)%hsta(1)%p` | Tracked daily; see [Phosphorus](../../../section-3-nutrients-pesticides/phosphorus/README.md) |
| $orgP_{\text{man},1}$ | `soil1(j)%man(1)%p` | Added by [manure applications](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L98-L105) with dynamic carbon |
| $\rho_b$ | `soil(j)%phys(1)%bd` | Input: [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $depth_1$ | `soil(j)%phys(1)%d` | [10 mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L81) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Active and stable mineral phosphorus are swapped:** the share for the active form is calculated from the [stable pool, and the reverse](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L59-L60). The stable pool normally starts [four times as large](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L109) as the active pool, so erosion removes about four times too much from the active pool and only about a quarter of the correct amount from the stable pool. The total reported for both forms is not affected unless a pool runs out (from source reading).
* **Humus phosphorus is not eroded with the dynamic carbon model:** the calculation reads the stable humus pool, which is [filled only with static carbon](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L127-L144). The slow and passive humus pools that [hold phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L170-L179) in the dynamic carbon model are never read or reduced. Organic phosphorus lost with sediment is therefore zero unless manure has been applied (from source reading).
* **Manure phosphorus is counted twice:** the manure pool is [added twice](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L56-L58) to the total, and the loss is [subtracted from it twice](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L91-L97). This affects only the dynamic carbon model (from source reading).

</details>

### Changes from SWAT 2009

* Phosphorus in the fresh organic pool of the soil is not included in the concentration.
* With the dynamic carbon model, phosphorus in a separate manure pool is included.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.4, Eqs. 4:2.4.1–4:2.4.2, pp. 273–274. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=298)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
