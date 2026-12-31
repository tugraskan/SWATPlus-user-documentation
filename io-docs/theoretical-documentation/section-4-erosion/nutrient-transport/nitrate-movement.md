# Nitrate Movement

Most soil minerals are negatively charged at normal pH, and the net interaction with anions such as nitrate is a repulsion from particle surfaces. This repulsion is termed negative adsorption or anion exclusion.

Anions are excluded from the area immediately adjacent to mineral surfaces due to preferential attraction of cations to these sites. This process has a direct impact on the transport of anions through the soil, for it effectively excludes anions from the slowest moving portion of the soil water volume found closest to the charged particle surfaces (Jury et al., 1991). In effect, the net pathway of the anion through the soil is shorter than it would be if all the soil water had to be used (Thomas and McMahon, 1972).

Nitrate may be transported with surface runoff, lateral flow, tile flow, or percolation. To calculate the amount of nitrate moved with the water, the concentration of nitrate in the mobile water is calculated. This concentration is then multiplied by the volume of water moving in each pathway to obtain the mass of nitrate lost from the soil layer.

### Mobile-Water Nitrate Concentration

In layer $ly$, the nitrate concentration in the mobile water fraction is calculated:

$$conc_{\text{NO3,mobile}} = \frac{\text{NO3}_{ly}\left(1 - \exp\!\left[\dfrac{-w_{\text{mobile}}}{(1 - \theta_e)\,SAT_{ly}}\right]\right)}{w_{\text{mobile}}} \qquad \text{4:2.1.1}$$

where:

* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water for layer $ly$ (kg N/(ha mm)),
* $\text{NO3}_{ly}$ is the amount of nitrate in layer $ly$ (kg N/ha),
* $w_{\text{mobile}}$ is total mobile water leaving layer $ly$ on the day (mm H2O),
* $\theta_e$ is the fraction of porosity from which anions are excluded (dimensionless), and
* $SAT_{ly}$ is the water that layer $ly$ can hold between wilting point and saturation (mm H2O).

Mobile water in the top surface layer is summed across surface runoff, lateral flow, tile drainage, and vertical percolation:

$$w_{\text{mobile}} = Q_{\text{surf}} + Q_{\text{lat},1} + Q_{\text{tile},1} + w_{\text{perc},1} \qquad \text{4:2.1.2}$$

where:

* $w_{\text{mobile}}$ is total mobile water leaving layer 1 on the day (mm H2O),
* $Q_{\text{surf}}$ is surface runoff generated on the day (mm H2O),
* $Q_{\text{lat},1}$ is lateral flow from layer 1 (mm H2O),
* $Q_{\text{tile},1}$ is tile drainage if the tile drain is located in layer 1 (mm H2O), and
* $w_{\text{perc},1}$ is percolation out of layer 1 (mm H2O).

Mobile water in underlying soil layers excludes surface runoff:

$$w_{\text{mobile}} = Q_{\text{lat},ly} + Q_{\text{tile},ly} + w_{\text{perc},ly} \qquad \text{4:2.1.3}$$

where:

* $w_{\text{mobile}}$ is total mobile water leaving layer $ly$ on the day (mm H2O),
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ (mm H2O),
* $Q_{\text{tile},ly}$ is tile drainage if the tile drain is located in layer $ly$ (mm H2O), and
* $w_{\text{perc},ly}$ is percolation to the underlying layer (mm H2O).

### Surface Runoff and Lateral Flow

Surface runoff is allowed to interact with and transport nutrients from the top 10 mm of soil. Nitrate removed in surface runoff is calculated:

$$\text{NO3}_{\text{surf}} = \beta_{\text{NO3}}\,conc_{\text{NO3,mobile}}\,Q_{\text{surf}} \qquad \text{4:2.1.4}$$

where:

* $\text{NO3}_{\text{surf}}$ is nitrate removed in surface runoff (kg N/ha),
* $\beta_{\text{NO3}}$ is the nitrate percolation coefficient (dimensionless),
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water for layer 1 (kg N/(ha mm)), and
* $Q_{\text{surf}}$ is surface runoff generated on the day (mm H2O).

The nitrate percolation coefficient allows the user to set the concentration of nitrate in surface runoff to a fraction of the concentration in percolate.

Nitrate removed in lateral flow is calculated:

$$\text{NO3}_{\text{lat},ly} = conc_{\text{NO3,mobile}}\,Q_{\text{lat},ly} \qquad \text{4:2.1.5}$$

where:

* $\text{NO3}_{\text{lat},ly}$ is nitrate removed in lateral flow from layer $ly$ (kg N/ha),
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water for layer $ly$ (kg N/(ha mm)), and
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ (mm H2O).

### Tile Drainage

When tile drainage occurs ($Q_{\text{tile}} > 0$), nitrate is taken from the tile-drained layer and all layers below it, assuming that a rising water table moves nitrate upward. The concentration of nitrate in tile water is calculated:

$$conc_{\text{NO3,tile}} = \frac{\text{NO3}_{\text{tile,sum}}\left(1 - \exp\!\left[\dfrac{-Q_{\text{tile}}}{(1 - \theta_e)\,SAT_{\text{tile,sum}}}\right]\right)}{Q_{\text{tile}}} \qquad \text{4:2.1.6}$$

where:

* $conc_{\text{NO3,tile}}$ is mobile tile-water nitrate concentration (kg N/(ha mm)),
* $\text{NO3}_{\text{tile,sum}}$ is summed nitrate mass from the tile-drained layer through the bottom soil layer (kg N/ha),
* $Q_{\text{tile}}$ is daily tile drainage discharge (mm H2O),
* $\theta_e$ is the fraction of porosity from which anions are excluded (dimensionless), and
* $SAT_{\text{tile,sum}}$ is the water that these layers can hold between wilting point and saturation (mm H2O).

Tile nitrate loss is scaled by the tile nitrate percolation coefficient:

$$\text{NO3}_{\text{tile}} = \beta_{\text{tile}}\,conc_{\text{NO3,tile}}\,Q_{\text{tile}} \qquad \text{4:2.1.7}$$

where:

* $\text{NO3}_{\text{tile}}$ is nitrate removed in tile flow (kg N/ha),
* $\beta_{\text{tile}}$ is the tile nitrate percolation coefficient (dimensionless),
* $conc_{\text{NO3,tile}}$ is mobile tile-water nitrate concentration (kg N/(ha mm)), and
* $Q_{\text{tile}}$ is daily tile drainage discharge (mm H2O).

### Percolation

Nitrate leached to the underlying layer (or out of the bottom layer as profile percolation loss) is calculated:

$$\text{NO3}_{\text{perc},ly} = conc_{\text{NO3,mobile}}\,w_{\text{perc},ly} \qquad \text{4:2.1.8}$$

where:

* $\text{NO3}_{\text{perc},ly}$ is nitrate moved to the underlying layer by percolation (kg N/ha),
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water for layer $ly$ (kg N/(ha mm)), and
* $w_{\text{perc},ly}$ is percolation out of layer $ly$ (mm H2O).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Nitrate concentration in mobile water | 4:2.1.1–4:2.1.3 | Direct, with tile flow added. |
| Nitrate in surface runoff | 4:2.1.4 | Direct; see known implementation issues below. |
| Nitrate in lateral flow | 4:2.1.5 | Modified from SWAT 2009. The percolation coefficient is no longer applied in the top layer. |
| Nitrate in tile flow | 4:2.1.6–4:2.1.7 | New in SWAT+; see known implementation issues below. |
| Nitrate in percolation | 4:2.1.8 | Direct. |

SWAT+ works down through the soil layers once a day. In each layer it finds the nitrate concentration in mobile water. In the top layer it then removes nitrate with surface runoff:

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L76-L96)

```fortran
        !! determine concentration of nitrate in mobile water
        if (jj == 1) then
          sro = surfq(j)
        else
          sro = 0.
        end if
        vv = soil(j)%ly(jj)%prk + sro + soil(j)%ly(jj)%flat + 1.e-10
        if (hru(j)%lumv%ldrain == jj) vv = vv + qtile
        ww = -vv / ((1. - soil(j)%anion_excl) * soil(j)%phys(jj)%ul)
        if (ww < -80.0) then   ! This check was added to prevent gfortran aborting on the Exp(ww) function below.
          ww = -80
        endif
        vno3 = soil1(j)%mn(jj)%no3 * (1. - Exp(ww))
        co = Max(vno3 / vv, 0.)     !kg/ha/mm (if * 100 = ppm)

        !! calculate nitrate in surface runoff
        if (jj == 1) then
          surqno3(j) = surfq(j) * hru(j)%nut%nperco * co
          surqno3(j) = Min(surqno3(j), soil1(j)%mn(jj)%no3)
          soil1(j)%mn(jj)%no3 = max(0.0001,soil1(j)%mn(jj)%no3 - surqno3(j))
        endif
```

In the layer that contains the tile drain, it calculates tile nitrate from that layer and all layers below, and then [removes it](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L115-L126) starting from the drain layer:

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L105-L114)

```fortran
          do jlo = jj, soil(j)%nly
            ul_sum = ul_sum + soil(j)%phys(jlo)%ul
            no3_sum = no3_sum + soil1(j)%mn(jlo)%no3
            st_sum = st_sum + soil(j)%phys(jlo)%st
          end do
          vv = qtile
          ww = -vv / ((1. - soil(j)%anion_excl) * ul_sum)
          vno3 = no3_sum * (1. - Exp(ww))
          co = Max(vno3 / vv, 0.)     !kg/ha/mm (if * 100 = ppm)
          tileno3(j) = co * hru(j)%nut%nperco_lchtile  * qtile
```

Lateral flow and percolation are calculated last. Nitrate that percolates is added to the next layer, or leaves the soil profile from the bottom layer:

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L130-L142)

```fortran
        if (jj == 1) then
          ssfnlyr = co * soil(j)%ly(jj)%flat
        else
          ssfnlyr = co * soil(j)%ly(jj)%flat
        end if
        ssfnlyr = Min(ssfnlyr, soil1(j)%mn(jj)%no3)
        latno3(j) = latno3(j) + ssfnlyr
        soil1(j)%mn(jj)%no3 = max(0.0001,soil1(j)%mn(jj)%no3 - ssfnlyr)

        !! calculate nitrate in percolate
        percnlyr = co * soil(j)%ly(jj)%prk
        percnlyr = Min(percnlyr, soil1(j)%mn(jj)%no3)
        soil1(j)%mn(jj)%no3 = max(0.0001,soil1(j)%mn(jj)%no3 - percnlyr)
```

No pathway can remove more nitrate than the layer contains.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $conc_{\text{NO3,mobile}}$ | `co` | Calculated from the equation above |
| $\text{NO3}_{ly}$ | `soil1(j)%mn(jj)%no3` | Tracked daily; see [Nitrogen](../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/README.md) |
| $w_{\text{mobile}}$ | `vv` | Calculated from the equations above |
| $\theta_e$ | `soil(j)%anion_excl` | Input: [anion\_excl](../../../introduction-1/soils/soils.sol/anion_excl.md) in `soils.sol`; a value of zero is [replaced with 0.5](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L52) |
| $SAT_{ly}$ | `soil(j)%phys(jj)%ul` | Calculated from [soil properties](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L146-L147) |
| $Q_{\text{surf}}$ | `surfq(j)` | Calculated daily; see [Surface Runoff](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $Q_{\text{lat},1}$, $Q_{\text{lat},ly}$ | `soil(j)%ly(jj)%flat` | Calculated daily; see [Lateral Flow](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/README.md) |
| $Q_{\text{tile}}$, $Q_{\text{tile},1}$, $Q_{\text{tile},ly}$ | `qtile` | Calculated daily; see [Tile Drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) |
| $w_{\text{perc},1}$, $w_{\text{perc},ly}$ | `soil(j)%ly(jj)%prk` | Calculated daily; see [Soil Water](../../section-2-hydrology/chapter-2-3-soil-water/README.md) |
| $\text{NO3}_{\text{surf}}$ | `surqno3(j)` | Calculated from the equation above |
| $\beta_{\text{NO3}}$ | `hru(j)%nut%nperco` | Input: [n\_perc](../../../introduction-1/basin-1/parameters.bsn/n_perc.md) in `parameters.bsn`; a value of zero is [replaced with 0.1](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L17) |
| $\text{NO3}_{\text{lat},ly}$ | `ssfnlyr` | Calculated from the equation above |
| $conc_{\text{NO3,tile}}$ | `co` | Calculated from the equation above |
| $\text{NO3}_{\text{tile,sum}}$, $SAT_{\text{tile,sum}}$ | `no3_sum`, `ul_sum` | Summed from the drain layer to the bottom layer |
| $\text{NO3}_{\text{tile}}$ | `tileno3(j)` | Calculated from the equation above |
| $\beta_{\text{tile}}$ | `hru(j)%nut%nperco_lchtile` | Input: [nperco\_lchtile](../../../introduction-1/basin-1/parameters.bsn/nperco_lchtile.md) in `parameters.bsn`; a value of zero is [replaced with 0.5](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L30) |
| $\text{NO3}_{\text{perc},ly}$ | `percnlyr` | Calculated from the equation above |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Nitrate released from a wetland, pond, or paddy is lost:** the nitrate leaving the water body is [added to the surface runoff load](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L264), but this calculation runs later the same day and [replaces it](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L93) with nitrate from the top soil layer. The released nitrate leaves the water body and never reaches a channel (from source reading).
* **Lateral flow and percolation use the tile concentration in the drain layer:** on days with tile flow, the [tile calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L113) overwrites the nitrate concentration of that layer. Nitrate in lateral flow and percolation from the layer is then calculated with the wrong concentration (from source reading).
* **Calibrating the basin-wide coefficients has no effect:** each HRU [copies](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L33-L35) `nperco` and `nperco_lchtile` at startup, before calibration changes the [basin values](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L408-L410). The HRU versions, [`nperco_h`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L352-L354) and `nperco_lchtile_h`, do work (from source reading).

</details>

### Changes from SWAT 2009

* Tile flow carries nitrate, with its own percolation coefficient.
* The nitrate percolation coefficient no longer reduces nitrate in lateral flow from the top 10 mm.
* The equations are renumbered. Equations 4:2.1.1 to 4:2.1.4 are 4:2.1.2 to 4:2.1.5 in the SWAT 2009 report, Equation 4:2.1.5 replaces 4:2.1.6 and 4:2.1.7, and Equation 4:2.1.8 is the same.

### Related literature

* Jury, W. A., W. R. Gardner, and W. H. Gardner. (1991). *Soil physics* (5th ed.). John Wiley & Sons.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.1, Eqs. 4:2.1.2–4:2.1.8, pp. 269–270. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=294)
* Thomas, G. W., and M. McMahon. (1972). *The relation between soil characteristics, water movement and nitrate concentration of ground water*. University of Kentucky Water Resources Institute, Research Report No. 52.
