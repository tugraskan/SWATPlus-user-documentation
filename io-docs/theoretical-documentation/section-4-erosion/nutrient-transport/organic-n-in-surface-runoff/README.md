# Organic N in Surface Runoff

Organic nitrogen attached to soil particles may be transported by surface runoff to the main channel. This form of nitrogen is associated with the sediment loading from the HRU, and changes in sediment loading will be reflected in the organic nitrogen loading. The amount of organic nitrogen transported with sediment to the stream is calculated with a loading function developed by McElroy et al. (1976) and modified by Williams and Hann (1978):

$$orgN_{\text{surf}} = 0.001\,conc_{\text{orgN}}\,\frac{sed}{\text{area}_{\text{hru}}}\,\varepsilon_{\text{N:sed}} \qquad \text{4:2.2.1}$$

where:

* $orgN_{\text{surf}}$ is the amount of organic nitrogen transported to the main channel in surface runoff (kg N/ha),
* $conc_{\text{orgN}}$ is the concentration of organic nitrogen in the top 10 mm of soil (g N/metric ton soil),
* $sed$ is the sediment yield on a given day (metric tons),
* $\text{area}_{\text{hru}}$ is the HRU area (ha), and
* $\varepsilon_{\text{N:sed}}$ is the nitrogen [enrichment ratio](enrichment-ratio.md) (dimensionless).

The concentration of organic nitrogen in the soil surface layer is calculated:

$$conc_{\text{orgN}} = 100\,\frac{orgN_{\text{sta},1} + orgN_{\text{act},1}}{\rho_b\,depth_1} \qquad \text{4:2.2.2}$$

where:

* $conc_{\text{orgN}}$ is the concentration of organic nitrogen in the top 10 mm of soil (g N/metric ton soil),
* $orgN_{\text{sta},1}$ is nitrogen in the stable organic pool in the top 10 mm (kg N/ha),
* $orgN_{\text{act},1}$ is nitrogen in the active organic pool in the top 10 mm (kg N/ha),
* $\rho_b$ is the bulk density of the first soil layer ($\text{Mg/m}^{3}$), and
* $depth_1$ is the depth of the soil surface layer (mm).

When the [dynamic carbon model](../../../section-3-nutrients-pesticides/carbon/README.md) is used, nitrogen in passive humus, slow humus, and surface residue takes the place of the stable and active pools. The carbon that is lost at the same time is described on the [Organic Carbon Losses](organic-carbon-losses.md) page.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Organic nitrogen attached to sediment | 4:2.2.1 | Direct. |
| Organic nitrogen concentration | 4:2.2.2 | Modified from SWAT 2009. The fresh organic pool is left out, and the dynamic carbon model uses different pools; see known implementation issues below. |

The [carbon](../../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in `codes.bsn` selects the method. Both run only on days with [surface runoff and rain or snowmelt](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L537), after sediment yield is calculated.

With static carbon, the two equations are combined:

[`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L34-L48)

```fortran
      orgn_kgha = soil1(j)%hsta(1)%n + soil1(j)%hact(1)%n
      !! kg/ha = t/m3 * mm * 10,000 m2/ha * m/1000 mm * 1000 kg/t
      wt1 = 10000. * soil(j)%phys(1)%bd * soil(j)%phys(1)%d

      if (hru(j)%hyd%erorgn > .001) then
        er = hru(j)%hyd%erorgn
      else
        er = enratio
      end if

      frac = orgn_kgha * er / wt1

      !! HRU calculations
      !! kg/ha = t / ha * 1000. kg/t
      sedorgn(j) = 1000. * frac * sedyld(j) / hru(j)%area_ha
```

The nitrogen is then [removed](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L50-L65) from the active and stable pools in proportion to their size.

With the dynamic carbon model, the same calculation uses the humus and residue pools:

[`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L66-L78)

```fortran
      c_ly1 = soil1(j)%hp(1)%n + soil1(j)%hs(1)%n + pl_mass(j)%abg_rsd_tot%n
      !! wt = sol_bd(1,j) * sol_z(1,j) * 10. (tons/ha) -> wt1 = wt/1000
      wt1 = soil(j)%phys(1)%bd * soil(j)%phys(1)%d / 100.

      if (hru(j)%hyd%erorgn > .001) then
        er = hru(j)%hyd%erorgn
      else
        er = enratio
      end if

      !! organic n leaving hru
      conc = c_ly1 * er / wt1
      sedorgn(j) = .001 * conc * sedyld(j) / hru(j)%area_ha
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgN_{\text{surf}}$ | `sedorgn(j)` | Calculated from the equation above |
| $conc_{\text{orgN}}$ | Combined with other terms in `frac` or `conc` | Calculated from the equation above |
| $sed$ | `sedyld(j)` | Calculated daily; see [Sediment](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Input: [area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` |
| $\varepsilon_{\text{N:sed}}$ | `er` | Input: [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd` if greater than 0.001; otherwise [calculated](enrichment-ratio.md) |
| $orgN_{\text{sta},1}$ | `soil1(j)%hsta(1)%n`, or `soil1(j)%hp(1)%n` with dynamic carbon | Tracked daily; see [Nitrogen](../../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/README.md) |
| $orgN_{\text{act},1}$ | `soil1(j)%hact(1)%n`, or `soil1(j)%hs(1)%n` plus `pl_mass(j)%abg_rsd_tot%n` with dynamic carbon | Tracked daily; see [Nitrogen](../../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/README.md) |
| $\rho_b$ | `soil(j)%phys(1)%bd` | Input: [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $depth_1$ | `soil(j)%phys(1)%d` | [10 mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L81) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

All three apply only to the dynamic carbon model.

* **Residue nitrogen is not reduced correctly:** the [loop over plants](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L86-L88) reduces the residue nitrogen of the first plant once for every plant in the HRU, and leaves the other plants unchanged. The total for all plants, which is used to calculate the next loss, is not reduced (from source reading).
* **Soil litter nitrogen disappears:** nitrogen in [soil litter](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L89-L91) is reduced along with the other pools, but it is not included in the load carried by sediment (from source reading).
* **Nitrogen pools can become negative:** when the calculated loss is larger than the nitrogen present, [nothing limits it](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L81-L85) to the amount available. This could happen on days with extreme erosion (from source reading).

</details>

### Changes from SWAT 2009

* Nitrogen in the fresh organic pool of the soil is not included in the concentration.
* With the dynamic carbon model, nitrogen in humus and surface residue is used instead of the stable and active pools.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.2, Eqs. 4:2.2.1–4:2.2.2, p. 271. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=296)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
