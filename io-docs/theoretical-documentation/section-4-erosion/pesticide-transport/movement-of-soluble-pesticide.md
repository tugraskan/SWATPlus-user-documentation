# Movement of Soluble Pesticide

Dissolved pesticide may leave a soil layer with surface runoff, subsurface lateral flow, tile drainage, or vertical percolation. The rate of change of pesticide mass stored in a soil layer due to transport in mobile water is proportional to the solution concentration and the mobile flow volume:

$$\frac{dpst_{s,ly}}{dt} = 0.01 \cdot C_{\text{solution}} \cdot w_{\text{mobile}} \qquad \text{4:3.2.1}$$

where:

* $pst_{s,ly}$ is the amount of pesticide in soil layer $ly$ ($\text{kg pst/ha}$),
* $C_{\text{solution}}$ is the dissolved pesticide concentration ($\text{mg/L}$ or $\text{g/ton}$), and
* $w_{\text{mobile}}$ is the total mobile water leaving the layer on a given day ($\text{mm H}_{2}\text{O}$).

In SWAT+, $w_{\text{mobile}}$ for soil layer 1 includes surface runoff, subsurface tile drainage (if present in layer 1), lateral flow, and vertical percolation:

$$w_{\text{mobile}} = Q_{\text{surf}} + Q_{\text{tile}} + Q_{\text{lat},1} + w_{\text{perc},1} \qquad \text{4:3.2.2}$$

where:

* $w_{\text{mobile}}$ is the daily mobile water leaving layer 1 ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{tile}}$ is daily subsurface tile flow if the tile drain is in layer 1 ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{lat},1}$ is lateral flow from layer 1 ($\text{mm H}_{2}\text{O}$), and
* $w_{\text{perc},1}$ is percolation out of layer 1 ($\text{mm H}_{2}\text{O}$).

For lower soil layers ($ly > 1$), mobile water excludes surface runoff:

$$w_{\text{mobile}} = Q_{\text{tile}} + Q_{\text{lat},ly} + w_{\text{perc},ly} \qquad \text{4:3.2.3}$$

where:

* $w_{\text{mobile}}$ is the daily mobile water leaving layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{tile}}$ is daily subsurface tile flow if the tile drain is in layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ ($\text{mm H}_{2}\text{O}$), and
* $w_{\text{perc},ly}$ is percolation to the underlying layer ($\text{mm H}_{2}\text{O}$).

The total mass of pesticide stored in layer $ly$ is the sum of dissolved and sorbed phases:

$$pst_{s,ly} = 0.01 \cdot \left(C_{\text{solution}} \cdot SAT_{ly} + C_{\text{solidphase}} \cdot \rho_b \cdot depth_{ly}\right) \qquad \text{4:3.2.4}$$

where:

* $pst_{s,ly}$ is the amount of pesticide in soil layer $ly$ ($\text{kg pst/ha}$),
* $C_{\text{solution}}$ is the dissolved pesticide concentration ($\text{mg/L}$ or $\text{g/ton}$),
* $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $C_{\text{solidphase}}$ is the sorbed concentration ($\text{mg/kg}$ or $\text{g/ton}$),
* $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{ly}$ is layer thickness ($\text{mm}$).

Substituting Equation 4:3.1.1 ($C_{\text{solidphase}} = K_p \cdot C_{\text{solution}}$) yields:

$$pst_{s,ly} = 0.01 \cdot \left(C_{\text{solution}} \cdot SAT_{ly} + C_{\text{solution}} \cdot K_p \cdot \rho_b \cdot depth_{ly}\right) \qquad \text{4:3.2.5}$$

where:

* $pst_{s,ly}$ is the amount of pesticide in soil layer $ly$ ($\text{kg pst/ha}$),
* $C_{\text{solution}}$ is the dissolved pesticide concentration ($\text{mg/L}$ or $\text{g/ton}$),
* $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{ly}$ is layer thickness ($\text{mm}$).

Rearranging Equation 4:3.2.5 gives the dissolved concentration in soil water:

$$C_{\text{solution}} = \frac{pst_{s,ly}}{0.01 \cdot \left(SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}\right)} \qquad \text{4:3.2.6}$$

where:

* $C_{\text{solution}}$ is the dissolved pesticide concentration ($\text{mg/L}$ or $\text{g/ton}$),
* $pst_{s,ly}$ is the amount of pesticide in soil layer $ly$ ($\text{kg pst/ha}$),
* $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{ly}$ is layer thickness ($\text{mm}$).

Combining Equations 4:3.2.6 and 4:3.2.1 gives the first-order removal rate:

$$\frac{dpst_{s,ly}}{dt} = \frac{pst_{s,ly} \cdot w_{\text{mobile}}}{SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}} \qquad \text{4:3.2.7}$$

where:

* $pst_{s,ly}$ is the amount of pesticide in soil layer $ly$ ($\text{kg pst/ha}$),
* $w_{\text{mobile}}$ is the daily mobile water leaving layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{ly}$ is layer thickness ($\text{mm}$).

Integrating Equation 4:3.2.7 over one day gives the remaining pesticide mass:

$$pst_{s,ly,t} = pst_{s,ly,o} \cdot \exp\!\left[\frac{-w_{\text{mobile}}}{SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}}\right] \qquad \text{4:3.2.8}$$

where:

* $pst_{s,ly,t}$ is the final pesticide mass in layer $ly$ after one day ($\text{kg pst/ha}$),
* $pst_{s,ly,o}$ is the initial pesticide mass in layer $ly$ ($\text{kg pst/ha}$),
* $w_{\text{mobile}}$ is the daily mobile water leaving layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{ly}$ is layer thickness ($\text{mm}$).

Subtracting $pst_{s,ly,t}$ from $pst_{s,ly,o}$ gives the total mass mobilized into flowing water:

$$pst_{\text{flow}} = pst_{s,ly,o} \cdot \left(1 - \exp\!\left[\frac{-w_{\text{mobile}}}{SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}}\right]\right) \qquad \text{4:3.2.9}$$

where:

* $pst_{\text{flow}}$ is the total pesticide mass mobilized into mobile water from layer $ly$ ($\text{kg pst/ha}$),
* $pst_{s,ly,o}$ is the initial pesticide mass in layer $ly$ ($\text{kg pst/ha}$),
* $w_{\text{mobile}}$ is the daily mobile water leaving layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $K_p$ is the soil adsorption coefficient ($\text{m}^{3}\text{/Mg}$),
* $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and
* $depth_{ly}$ is layer thickness ($\text{mm}$).

SWAT+ computes the dissolved concentration in mobile water by dividing $pst_{\text{flow}}$ by total layer outflow $w_{\text{mobile}}$, capped by aqueous pesticide solubility:

$$conc_{\text{pst,flow}} = \min\!\left[\frac{pst_{\text{flow}}}{w_{\text{mobile}}},\,\frac{pst_{\text{sol}}}{100}\right] \qquad \text{4:3.2.10}$$

where:

* $conc_{\text{pst,flow}}$ is the mobile-water pesticide concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$),
* $pst_{\text{flow}}$ is the total pesticide mass mobilized into mobile water ($\text{kg pst/ha}$),
* $w_{\text{mobile}}$ is the daily mobile water leaving layer $ly$ ($\text{mm H}_{2}\text{O}$), and
* $pst_{\text{sol}}$ is the water solubility of the pesticide ($\text{mg/L}$).

SWAT+ applies Equation 4:3.2.10 uniformly across all soil layers and multiplies the resulting concentration by the pesticide percolation coefficient $\beta_{\text{pst}}$ when extracting surface runoff and layer-1 lateral flow. Vertical percolation out of layer $ly$ is calculated as:

$$pst_{\text{perc},ly} = conc_{\text{pst,flow}} \cdot w_{\text{perc},ly} \qquad \text{4:3.2.11}$$

where:

* $pst_{\text{perc},ly}$ is pesticide percolated to layer $ly + 1$ or leached from the bottom of the soil profile ($\text{kg pst/ha}$),
* $conc_{\text{pst,flow}}$ is the mobile-water pesticide concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$), and
* $w_{\text{perc},ly}$ is percolation out of layer $ly$ ($\text{mm H}_{2}\text{O}$).

Lateral flow pesticide loss from layer 1 is scaled by $\beta_{\text{pst}}$:

$$pst_{\text{lat},1} = \beta_{\text{pst}} \cdot conc_{\text{pst,flow}} \cdot Q_{\text{lat},1} \qquad \text{4:3.2.12}$$

where:

* $pst_{\text{lat},1}$ is pesticide lost in lateral flow from layer 1 ($\text{kg pst/ha}$),
* $\beta_{\text{pst}}$ is the pesticide percolation coefficient (dimensionless),
* $conc_{\text{pst,flow}}$ is the mobile-water pesticide concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$), and
* $Q_{\text{lat},1}$ is lateral flow from layer 1 ($\text{mm H}_{2}\text{O}$).

Lateral flow pesticide loss from underlying layers ($ly > 1$) uses the unscaled mobile concentration:

$$pst_{\text{lat},ly} = conc_{\text{pst,flow}} \cdot Q_{\text{lat},ly} \qquad \text{4:3.2.13}$$

where:

* $pst_{\text{lat},ly}$ is pesticide lost in lateral flow from layer $ly$ ($\text{kg pst/ha}$),
* $conc_{\text{pst,flow}}$ is the mobile-water pesticide concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$), and
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ ($\text{mm H}_{2}\text{O}$).

Surface runoff pesticide loss from layer 1 is scaled by $\beta_{\text{pst}}$:

$$pst_{\text{surf}} = \beta_{\text{pst}} \cdot conc_{\text{pst,flow}} \cdot Q_{\text{surf}} \qquad \text{4:3.2.14}$$

where:

* $pst_{\text{surf}}$ is pesticide lost in surface runoff ($\text{kg pst/ha}$),
* $\beta_{\text{pst}}$ is the pesticide percolation coefficient (dimensionless),
* $conc_{\text{pst,flow}}$ is the mobile-water pesticide concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$), and
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

When a soil layer contains a subsurface tile drain, tile-drainage pesticide loss is calculated as:

$$pst_{\text{tile},ly} = conc_{\text{pst,flow}} \cdot Q_{\text{tile}}$$

where:

* $pst_{\text{tile},ly}$ is pesticide lost in subsurface tile drainage from layer $ly$ ($\text{kg pst/ha}$),
* $conc_{\text{pst,flow}}$ is the mobile-water pesticide concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$), and
* $Q_{\text{tile}}$ is daily subsurface tile flow ($\text{mm H}_{2}\text{O}$).

Each withdrawal is sequentially capped by the remaining layer pool mass.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Mobile-water pesticide mobilization | 4:3.2.1–4:3.2.10 | Modified (`pest_lch`). Uses drainable porosity `ul`, adds `+ 1.e-6` to `zdb1`, skips layers with `pest < 0.0001`, and uses unified `vf` denominator. |
| Surface, lateral, and percolation extraction | 4:3.2.11–4:3.2.14 | Direct (`pest_lch`). Scales `surq` and layer-1 `latq` by `percop`; caps each sequential withdrawal at remaining pool mass. |
| Tile drainage pesticide extraction | — | New in SWAT+ (`pest_lch`). Evaluates `co * qtile` when `ly == ldrain` and `qtile > 0.`. |

Layer partitioning (`kd` and `zdb1`, Equations 4:3.1.2 and 4:3.2.6) is documented in [Phase Distribution of Pesticide](phase-distribution-of-pesticide.md). Mobile flow volume (`vf`), solubility-capped concentration (`co`), surface runoff scaling (`csurf = percop * co`), and sequential extractions for `surq`, `tileq`, `latq`, and `perc` execute in [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L50-L97):

[`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L50-L97)

```fortran
            vf = soil(j)%ly(ly)%prk + soil(j)%ly(ly)%flat
            if (ly == 1) vf = vf + surfq(j)
            if (ly == hru(j)%lumv%ldrain) vf = vf + qtile

            !! compute concentration in the flow
            if (cs_soil(j)%ly(ly)%pest(k) >= 0.0001 .and. vf > 0.) then
              xx =  cs_soil(j)%ly(ly)%pest(k) * (1. - Exp(-vf / (zdb1 + 1.e-6)))
              co = xx / vf
              co = Min(pestdb(ipest_db)%solub / 100., co)
              csurf = bsn_prm%percop * co

              !! calculate pesticide lost in surface runoff
              if (surfq(j) > 0. .and. ly == 1) then
                yy = csurf * surfq(j)
                if (yy >  cs_soil(j)%ly(ly)%pest(k)) yy = cs_soil(j)%ly(ly)%pest(k)
                cs_soil(j)%ly(ly)%pest(k) =  cs_soil(j)%ly(ly)%pest(k) - yy
                hpestb_d(j)%pest(k)%surq = yy
              endif

              !! calculate pesticide lost in tile flow
              if (qtile > 0. .and. ly == hru(j)%lumv%ldrain) then
                yy = co * qtile
                if (yy > cs_soil(j)%ly(ly)%pest(k)) yy = cs_soil(j)%ly(ly)%pest(k)
                cs_soil(j)%ly(ly)%pest(k) = cs_soil(j)%ly(ly)%pest(k) - yy
                hpestb_d(j)%pest(k)%tileq = yy
              end if

              !! calculate pesticide lost in lateral flow - use surface runoff conc for first layer
              if (ly == 1) then
                yy = csurf * soil(j)%ly(ly)%flat
              else
                yy = co * soil(j)%ly(ly)%flat
              end if
              if (yy > cs_soil(j)%ly(ly)%pest(k)) yy = cs_soil(j)%ly(ly)%pest(k)
              cs_soil(j)%ly(ly)%pest(k) = cs_soil(j)%ly(ly)%pest(k) - yy
              hpestb_d(j)%pest(k)%latq = hpestb_d(j)%pest(k)%latq + yy

              !! calculate pesticide leaching
              xx = co * soil(j)%ly(ly)%prk
              if (xx > cs_soil(j)%ly(ly)%pest(k)) xx = cs_soil(j)%ly(ly)%pest(k)
              cs_soil(j)%ly(ly)%pest(k) = cs_soil(j)%ly(ly)%pest(k) - xx
              if (ly < soil(j)%nly) then
                cs_soil(j)%ly(ly+1)%pest(k) = cs_soil(j)%ly(ly+1)%pest(k) + xx
              else
                hpestb_d(j)%pest(k)%perc = xx
              end if

            end if  ! flow volume > 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{s,ly}$, $pst_{s,ly,o}$, $pst_{s,ly,t}$ | `cs_soil(j)%ly(ly)%pest(k)` | Layer pesticide mass ($\text{kg pst/ha}$) |
| $C_{\text{solution}}$, $C_{\text{solidphase}}$ | Folded into `co` via `kd` and `zdb1` | Phase concentrations ($\text{mg/L}$, $\text{mg/kg}$); see [Phase Distribution](phase-distribution-of-pesticide.md) |
| $w_{\text{mobile}}$ | `vf` (`prk + flat [+ surfq] [+ qtile]`) | Summed layer outflow ($\text{mm H}_{2}\text{O}$) |
| $Q_{\text{surf}}$, $Q_{\text{tile}}$, $Q_{\text{lat},1}$, $Q_{\text{lat},ly}$, $w_{\text{perc},1}$, $w_{\text{perc},ly}$ | `surfq(j)`, `qtile`, `soil(j)%ly(ly)%flat`, `soil(j)%ly(ly)%prk` | Soil water fluxes ($\text{mm H}_{2}\text{O}$); see [Section 2](../../section-2-hydrology/README.md) |
| $SAT_{ly}$ | `soil(j)%phys(ly)%ul` | Drainable porosity capacity (`(por - wp) * thick`, $\text{mm H}_{2}\text{O}$) |
| $K_p$ | `kd` (`koc * cbn(ly) / 100.`) | Calculated in `pest_lch`; $K_{oc}$ from [soil\_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) |
| $\rho_b$ | `soil(j)%phys(ly)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` ($\text{Mg/m}^{3}$) |
| $depth_{ly}$ | `soil(j)%phys(ly)%thick` | Layer thickness derived from [dp](../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` ($\text{mm}$) |
| $pst_{\text{flow}}$ | `xx` | Mobilized pesticide mass in `pest_lch` ($\text{kg pst/ha}$) |
| $conc_{\text{pst,flow}}$ | `co` | Solubility-capped mobile concentration ($\text{kg pst/(ha mm)}$) |
| $pst_{\text{sol}}$ | `pestdb(ipest_db)%solub` | [solub](../../../introduction-1/databases/pesticide.pes/solub.md) in `pesticide.pes` ($\text{mg/L}$) |
| $\beta_{\text{pst}}$ | `bsn_prm%percop` | [pest\_perc](../../../introduction-1/basin-1/parameters.bsn/pest_perc.md) in `parameters.bsn` |
| $pst_{\text{surf}}$, $pst_{\text{tile},ly}$, $pst_{\text{lat},1}$, $pst_{\text{lat},ly}$, $pst_{\text{perc},ly}$ | `hpestb_d(j)%pest(k)%surq`, `%tileq`, `%latq`, `%perc` | Calculated daily in `pest_lch`; called from [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L520-L521) |

### Changes from SWAT 2009

* Evaluates surface runoff interaction on `soil(j)%phys(1)%thick` (split to 10 mm by `soils_init` when the input first layer exceeds 19.5 mm, or retained as-is otherwise).
* Replaces SWAT 2009 Equation 4:3.2.10's $\beta_{\text{pst}}$-weighted denominator $w_{\text{perc,surf}} + \beta_{\text{pst}}(Q_{\text{surf}} + Q_{\text{lat,surf}})$ in layer 1 with Equation 4:3.2.10 (`co = xx / vf`, renumbering subsequent equations sequentially as 4:3.2.11–4:3.2.14), adds `+ 1.e-6` to `zdb1`, skips layers with pesticide mass `< 0.0001` kg/ha, and uses drainable porosity (`phys(ly)%ul`) rather than total saturation capacity.
* Adds subsurface tile-drainage extraction (`hpestb_d(j)%pest(k)%tileq = co * qtile`) when `ly == ldrain` and `qtile > 0`.

### Related literature

* Leonard, R. A., W. G. Knisel, and D. A. Still. (1987). GLEAMS: Groundwater loading effects of agricultural management systems. *Transactions of the ASAE*, 30(5), 1403–1418.
* Leonard, R. A., and R. D. Wauchope. (1980). Chapter 5: The pesticide submodel. In W. G. Knisel (Ed.), *CREAMS: A field-scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 88–112). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.2, Eqs. 4:3.2.1–4:3.2.15. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer models of watershed hydrology* (pp. 909–1000). Water Resources Publications.
