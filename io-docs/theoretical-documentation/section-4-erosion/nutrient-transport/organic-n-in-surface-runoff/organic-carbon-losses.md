# Organic Carbon Losses

When the [dynamic carbon model](../../../section-3-nutrients-pesticides/carbon/README.md) is used, organic carbon can leave the soil with sediment, surface runoff, lateral flow, and percolation (Zhang et al., 2013). Humus and litter carbon are lost with sediment. Microbial carbon is lost with sediment and with moving water.

### Carbon Lost with Sediment

The fraction of the surface soil that is eroded is calculated:

$$f_{\text{ero}} = \frac{1000\,sed}{\text{area}_{\text{hru}}\,M_{\text{soil},1}} \qquad \text{4:2.2.5}$$

where:

* $f_{\text{ero}}$ is the eroded fraction of the first soil layer (dimensionless),
* $sed$ is the sediment yield on a given day (metric tons),
* $\text{area}_{\text{hru}}$ is the HRU area (ha), and
* $M_{\text{soil},1}$ is the mass of soil without rock in the first layer (kg/ha).

The humus and litter carbon lost with sediment is:

$$C_{\text{sed}} = f_{\text{ero}}\,C_{\text{tot},1} \qquad \text{4:2.2.6}$$

where:

* $C_{\text{sed}}$ is the humus and litter carbon lost with sediment (kg C/ha),
* $f_{\text{ero}}$ is the eroded fraction of the first soil layer (dimensionless), and
* $C_{\text{tot},1}$ is the humus and litter carbon in the first soil layer (kg C/ha).

### Microbial Carbon Lost with Water

Microbial carbon that moves out of the first soil layer with water is calculated:

$$C_{\text{loss}} = C_{\text{mic},1}\left(1 - \exp\!\left[-\frac{w_{\text{tot},1}}{SAT_{1} + 0.0001\,k_{oc}\,C_{\text{all},1}}\right]\right) \qquad \text{4:2.2.7}$$

where:

* $C_{\text{loss}}$ is the microbial carbon leaving the first layer with water (kg C/ha),
* $C_{\text{mic},1}$ is the microbial carbon in the first layer (kg C/ha),
* $w_{\text{tot},1}$ is the surface runoff, lateral flow, and percolation leaving the first layer (mm H2O),
* $SAT_{1}$ is the water that the first layer can hold between wilting point and saturation (mm H2O),
* $k_{oc}$ is the organic carbon partition coefficient, and
* $C_{\text{all},1}$ is the humus, litter, and microbial carbon in the first layer (kg C/ha).

This loss is divided between percolation and horizontal flow. The concentration in percolate is:

$$conc_{\text{C,perc}} = \frac{C_{\text{loss}}}{w_{\text{perc},1} + r_{\text{C}}\left(Q_{\text{surf}} + Q_{\text{lat},1}\right)} \qquad \text{4:2.2.8}$$

where:

* $conc_{\text{C,perc}}$ is the concentration of microbial carbon in percolate (kg C/(ha mm)),
* $C_{\text{loss}}$ is the microbial carbon leaving the first layer with water (kg C/ha),
* $w_{\text{perc},1}$ is percolation out of the first layer (mm H2O),
* $r_{\text{C}}$ is the ratio of the concentration in runoff to the concentration in percolate (dimensionless),
* $Q_{\text{surf}}$ is surface runoff (mm H2O), and
* $Q_{\text{lat},1}$ is lateral flow from the first layer (mm H2O).

The concentration in surface runoff and lateral flow is $r_{\text{C}}$ times the concentration in percolate.

Part of the microbial carbon that remains is lost with sediment:

$$C_{\text{sed,mic}} = f_{\text{ero}}\,\frac{0.0001\,k_{oc}\,C_{\text{all},1}}{SAT_{1} + 0.0001\,k_{oc}\,C_{\text{all},1}}\left(C_{\text{mic},1} - C_{\text{loss}}\right) \qquad \text{4:2.2.9}$$

where:

* $C_{\text{sed,mic}}$ is the microbial carbon lost with sediment (kg C/ha),
* $f_{\text{ero}}$ is the eroded fraction of the first soil layer (dimensionless),
* $k_{oc}$ is the organic carbon partition coefficient,
* $C_{\text{all},1}$ is the humus, litter, and microbial carbon in the first layer (kg C/ha),
* $SAT_{1}$ is the water that the first layer can hold between wilting point and saturation (mm H2O),
* $C_{\text{mic},1}$ is the microbial carbon in the first layer (kg C/ha), and
* $C_{\text{loss}}$ is the microbial carbon leaving the first layer with water (kg C/ha).

In each deeper layer, microbial carbon arriving from above is added to the carbon already present, and the loss is:

$$C_{\text{loss},ly} = \left(C_{\text{mic},ly} + C_{\text{perc},ly-1}\right)\left(1 - \exp\!\left[-\frac{w_{\text{perc},ly} + Q_{\text{lat},ly}}{SAT_{ly}}\right]\right) \qquad \text{4:2.2.10}$$

where:

* $C_{\text{loss},ly}$ is the microbial carbon leaving layer $ly$ with water (kg C/ha),
* $C_{\text{mic},ly}$ is the microbial carbon in layer $ly$ (kg C/ha),
* $C_{\text{perc},ly-1}$ is the microbial carbon percolating from the layer above (kg C/ha),
* $w_{\text{perc},ly}$ is percolation out of layer $ly$ (mm H2O),
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ (mm H2O), and
* $SAT_{ly}$ is the water that layer $ly$ can hold between wilting point and saturation (mm H2O).

This loss is divided between lateral flow and percolation in proportion to the two flows.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Carbon lost with sediment | 4:2.2.5–4:2.2.6 | New in SWAT+. The eroded fraction cannot exceed 0.9; see known implementation issues below. |
| Microbial carbon lost from the first layer | 4:2.2.7–4:2.2.8 | New in SWAT+; see known implementation issues below. |
| Microbial carbon lost with sediment | 4:2.2.9 | New in SWAT+. |
| Microbial carbon lost from deeper layers | 4:2.2.10 | New in SWAT+; see known implementation issues below. |

These losses are calculated when the [carbon](../../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in `codes.bsn` is 2, right after [organic nitrogen](README.md). Carbon lost with sediment is calculated first:

[`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L107-L112)

```fortran
      soil1(j)%tot(1)%c = soil1(j)%hp(1)%c + soil1(j)%hs(1)%c + soil1(j)%meta(1)%c + soil1(j)%str(1)%c !Total organic carbon in layer 1
      ero_fr = MIN((sedyld(j)/hru(j)%area_ha) / (sol_mass / 1000.),.9) !fraction of soil erosion of total soil mass
      c_sed = ero_fr * soil1(j)%tot(1)%c
      soil1(j)%tot(1)%c = soil1(j)%tot(1)%c * (1.- ero_fr)
      soil1(j)%hs(1)%c = soil1(j)%hs(1)%c * (1.- ero_fr)
      soil1(j)%hp(1)%c = soil1(j)%hp(1)%c * (1.- ero_fr)
```

Microbial carbon is calculated next, if the first layer holds more than 0.01 kg C/ha:

[`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L120-L141)

```fortran
        koc = cb_wtr_coef%prmt_21
        soil1(j)%tot(1)%c = soil1(j)%str(1)%c + soil1(j)%meta(1)%c + soil1(j)%hp(1)%c +  &
                                                 soil1(j)%hs(1)%c + soil1(j)%microb(1)%c
        c_microb_fac = .0001 * koc * soil1(j)%tot(1)%c
        flo_loss_co = soil(j)%phys(1)%ul + c_microb_fac
        flo_tot = surfq(j) + soil(j)%ly(1)%prk + soil(j)%ly(1)%flat
        c_microb_loss = 0.
        if (flo_tot > 1.E-10) then
          !loss of biomass C
          c_microb_loss = soil1(j)%microb(1)%c * (1. - EXP(-flo_tot / flo_loss_co))
          !! cb_wtr_coef%prmt_44 is the ratio of soluble C conc - runoff/perc (0.1-1.)
          vert_conc = c_microb_loss / (soil(j)%ly(1)%prk + cb_wtr_coef%prmt_44 * (surfq(j) +  &
                                                                        soil(j)%ly(1)%flat))
          horiz_conc = cb_wtr_coef%prmt_44 * vert_conc
          c_vert = vert_conc * soil(j)%ly(1)%prk
          soil1(j)%microb(1)%c = soil1(j)%microb(1)%c - c_microb_loss
          c_surlat = vert_conc * (surfq(j) + soil(j)%ly(1)%flat)
          !! microbial carbon loss with sediment
          if (ero_fr > 0.) then
            c_horiz = c_microb_fac * soil1(j)%microb(1)%c / flo_loss_co
            c_microb_sed = ero_fr * c_horiz
          end if
```

The deeper layers follow, from the top down:

[`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L156-L169)

```fortran
      do ly = 2, soil(j)%nly
        c_microb_perc = soil1(j)%microb(ly)%c + c_vert
        c_vert = 0.
        if (c_microb_perc >=.01) then
          flo_tot = soil(j)%ly(ly)%prk + soil(j)%ly(ly)%flat
          if (flo_tot > 0.) then
            c_vert = c_microb_perc * (1. - EXP(-flo_tot / (soil(j)%phys(ly)%por *         &
                                       soil(j)%phys(ly)%thick - soil(j)%phys(ly)%wpmm)))
          end if
        end if
        soil(j)%ly(ly)%latc = c_vert * (soil(j)%ly(ly)%flat/(soil(j)%ly(ly)%prk +         &
                                                             soil(j)%ly(ly)%flat+1.e-6))
        soil(j)%ly(ly)%percc = c_vert - soil(j)%ly(ly)%latc
        soil1(j)%microb(ly)%c = c_microb_perc - c_vert
```

The losses appear in the HRU and landscape unit carbon output. They are not routed to channels, but the carbon lost with sediment is used to calculate [carbonaceous biological oxygen demand](../../water-quality-parameters/carbonaceous-biological-oxygen-demand/README.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_{\text{ero}}$ | `ero_fr` | Calculated from the equation above |
| $sed$ | `sedyld(j)` | Calculated daily; see [Sediment](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Input: [area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` |
| $M_{\text{soil},1}$ | `sol_mass` | Calculated from [layer depth, bulk density, and rock content](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L96) |
| $C_{\text{sed}}$, $C_{\text{sed,mic}}$ | `c_sed`, `c_microb_sed` | Calculated from the equations above |
| $C_{\text{tot},1}$, $C_{\text{all},1}$ | `soil1(j)%tot(1)%c` | Summed from the soil carbon pools; see [Sub-model Description](../../../section-3-nutrients-pesticides/carbon/sub-model-description.md) |
| $C_{\text{loss}}$, $C_{\text{loss},ly}$ | `c_microb_loss`, `c_vert` | Calculated from the equations above |
| $C_{\text{mic},1}$, $C_{\text{mic},ly}$ | `soil1(j)%microb(ly)%c` | Tracked daily; see [Sub-model Description](../../../section-3-nutrients-pesticides/carbon/sub-model-description.md) |
| $C_{\text{perc},ly-1}$ | `c_vert` from the layer above | Calculated for the previous layer |
| $w_{\text{tot},1}$ | `flo_tot` | Sum of the three flows |
| $Q_{\text{surf}}$ | `surfq(j)` | Calculated daily; see [Surface Runoff](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $Q_{\text{lat},1}$, $Q_{\text{lat},ly}$ | `soil(j)%ly(ly)%flat` | Calculated daily; see [Lateral Flow](../../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/README.md) |
| $w_{\text{perc},1}$, $w_{\text{perc},ly}$ | `soil(j)%ly(ly)%prk` | Calculated daily; see [Soil Water](../../../section-2-hydrology/chapter-2-3-soil-water/README.md) |
| $SAT_{1}$, $SAT_{ly}$ | `soil(j)%phys(1)%ul`, and `por * thick - wpmm` for deeper layers | Calculated from soil properties |
| $k_{oc}$ | `cb_wtr_coef%prmt_21` | Input: [prmt\_21](../../../../introduction-1/carbon/carbon.bsn/prmt_21.md) in `carbon.bsn` |
| $r_{\text{C}}$ | `cb_wtr_coef%prmt_44` | Input: [prmt\_44](../../../../introduction-1/carbon/carbon.bsn/prmt_44.md) in `carbon.bsn` |
| $conc_{\text{C,perc}}$ | `vert_conc` | Calculated from the equation above |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Too much carbon leaves with surface runoff and lateral flow:** the lower concentration for these flows is [calculated but not used](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L131-L136). They receive the percolate concentration instead. With the default ratio of 0.5, the carbon in these flows is twice as large as intended, and more carbon is reported than the layer loses (from source reading).
* **Eroded carbon does not balance:** [litter carbon](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L107-L109) is counted in the sediment load but stays in the soil. Surface residue carbon is [reduced](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L113-L115) but not counted (from source reading).
* **Lateral flow carbon leaves out the first layer:** the [reported total](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L182) adds only the layers below it (from source reading).
* **No losses are calculated on days without surface runoff:** the routine runs only when there is [surface runoff](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L537), so carbon in lateral flow and percolation is zero on all other days (from source reading).

</details>

### Changes from SWAT 2009

* Organic carbon losses are new in SWAT+. The SWAT 2009 report does not describe them.

### Related literature

* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
