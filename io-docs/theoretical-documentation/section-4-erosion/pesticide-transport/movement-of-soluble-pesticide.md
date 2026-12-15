# Movement of Soluble Pesticide

Dissolved pesticide may leave a soil layer with surface runoff, subsurface lateral flow, tile drainage, or vertical percolation. The rate of change of pesticide mass stored in a soil layer due to transport in mobile water is proportional to the solution concentration and the mobile flow volume:

$$\frac{dpst_{s,ly}}{dt} = 0.01 \cdot C_{\text{solution}} \cdot w_{\text{mobile}} \qquad \text{4:3.2.1}$$

where $pst_{s,ly}$ is the amount of pesticide in soil layer $ly$ ($\text{kg pst/ha}$), $C_{\text{solution}}$ is the dissolved pesticide concentration ($\text{mg/L}$ or $\text{g/ton}$), and $w_{\text{mobile}}$ is the total mobile water leaving the layer on a given day ($\text{mm H}_{2}\text{O}$). In SWAT+, $w_{\text{mobile}}$ includes surface runoff, subsurface tile drainage (if present in the layer), lateral flow, and vertical percolation:

$$w_{\text{mobile}} = Q_{\text{surf}} + Q_{\text{tile}} + Q_{\text{lat},1} + w_{\text{perc},1} \qquad \text{for layer 1} \qquad \text{4:3.2.2}$$

$$w_{\text{mobile}} = Q_{\text{tile}} + Q_{\text{lat},ly} + w_{\text{perc},ly} \qquad \text{for lower soil layers} \qquad \text{4:3.2.3}$$

where $w_{\text{mobile}}$ is the daily mobile water leaving layer $ly$ ($\text{mm H}_{2}\text{O}$), $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$), $Q_{\text{tile}}$ is daily subsurface tile flow from the drained layer ($\text{mm H}_{2}\text{O}$), $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ ($\text{mm H}_{2}\text{O}$), and $w_{\text{perc},ly}$ is percolation to the underlying layer ($\text{mm H}_{2}\text{O}$).

The total mass of pesticide stored in layer $ly$ is the sum of dissolved and sorbed phases:

$$pst_{s,ly} = 0.01 \cdot \left(C_{\text{solution}} \cdot SAT_{ly} + C_{\text{solidphase}} \cdot \rho_b \cdot depth_{ly}\right) \qquad \text{4:3.2.4}$$

where $SAT_{ly}$ is the mobile water capacity of layer $ly$ ($\text{mm H}_{2}\text{O}$), $C_{\text{solidphase}}$ is the sorbed concentration ($\text{mg/kg}$ or $\text{g/ton}$), $\rho_b$ is layer bulk density ($\text{Mg/m}^{3}$), and $depth_{ly}$ is layer thickness ($\text{mm}$). Substituting Equation 4:3.1.1 ($C_{\text{solidphase}} = K_p \cdot C_{\text{solution}}$) yields:

$$pst_{s,ly} = 0.01 \cdot \left(C_{\text{solution}} \cdot SAT_{ly} + C_{\text{solution}} \cdot K_p \cdot \rho_b \cdot depth_{ly}\right) \qquad \text{4:3.2.5}$$

which rearranges to:

$$C_{\text{solution}} = \frac{pst_{s,ly}}{0.01 \cdot \left(SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}\right)} \qquad \text{4:3.2.6}$$

Combining Equations 4:3.2.6 and 4:3.2.1 gives the first-order removal rate:

$$\frac{dpst_{s,ly}}{dt} = \frac{pst_{s,ly} \cdot w_{\text{mobile}}}{SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}} \qquad \text{4:3.2.7}$$

Integrating Equation 4:3.2.7 over one day gives the remaining pesticide mass:

$$pst_{s,ly,t} = pst_{s,ly,o} \cdot \exp\!\left[\frac{-w_{\text{mobile}}}{SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}}\right] \qquad \text{4:3.2.8}$$

where $pst_{s,ly,t}$ and $pst_{s,ly,o}$ are the final and initial layer pesticide masses ($\text{kg pst/ha}$). Subtracting $pst_{s,ly,t}$ from $pst_{s,ly,o}$ gives the total mass mobilized into flowing water:

$$pst_{\text{flow}} = pst_{s,ly,o} \cdot \left(1 - \exp\!\left[\frac{-w_{\text{mobile}}}{SAT_{ly} + K_p \cdot \rho_b \cdot depth_{ly}}\right]\right) \qquad \text{4:3.2.9}$$

SWAT+ computes the dissolved concentration in mobile water by dividing $pst_{\text{flow}}$ by total layer outflow $w_{\text{mobile}}$, capped by aqueous pesticide solubility:

$$conc_{\text{pst,flow}} = \min\!\left[\frac{pst_{\text{flow}}}{w_{\text{mobile}}},\,\frac{pst_{\text{sol}}}{100}\right] \qquad \text{4:3.2.11}$$

In legacy SWAT 2009, the surface runoff layer denominator applied the pesticide percolation coefficient $\beta_{\text{pst}}$ directly inside the flow denominator (Equation 4:3.2.10):

$$conc_{\text{pst,flow}} = \min\!\left[\frac{pst_{\text{flow}}}{w_{\text{perc,surf}} + \beta_{\text{pst}}\,\left(Q_{\text{surf}} + Q_{\text{lat,surf}}\right)},\,\frac{pst_{\text{sol}}}{100}\right] \qquad \text{4:3.2.10}$$

SWAT+ instead uses Equation 4:3.2.11 uniformly for all layers and multiplies the resulting concentration by $\beta_{\text{pst}}$ when extracting surface runoff and layer-1 lateral flow, where $conc_{\text{pst,flow}}$ is the mobile-water concentration ($\text{kg pst/(ha}\cdot\text{mm H}_{2}\text{O)}$), $pst_{\text{sol}}$ is the water solubility of the pesticide ($\text{mg/L}$), and $\beta_{\text{pst}}$ is the pesticide percolation coefficient.

Individual dissolved transport fluxes out of layer $ly$ are then evaluated as:

$$pst_{\text{perc},ly} = conc_{\text{pst,flow}} \cdot w_{\text{perc},ly} \qquad \text{4:3.2.12}$$

$$pst_{\text{lat},1} = \beta_{\text{pst}} \cdot conc_{\text{pst,flow}} \cdot Q_{\text{lat},1} \qquad \text{for layer 1} \qquad \text{4:3.2.13}$$

$$pst_{\text{lat},ly} = conc_{\text{pst,flow}} \cdot Q_{\text{lat},ly} \qquad \text{for lower layers} \qquad \text{4:3.2.14}$$

$$pst_{\text{surf}} = \beta_{\text{pst}} \cdot conc_{\text{pst,flow}} \cdot Q_{\text{surf}} \qquad \text{4:3.2.15}$$

$$pst_{\text{tile},ly} = conc_{\text{pst,flow}} \cdot Q_{\text{tile}} \qquad \text{for drained layer}$$

where $pst_{\text{perc},ly}$ is pesticide percolated to layer $ly + 1$ or leached from the bottom of the soil profile ($\text{kg pst/ha}$), $pst_{\text{lat},ly}$ is pesticide lost in lateral flow ($\text{kg pst/ha}$), $pst_{\text{surf}}$ is pesticide lost in surface runoff ($\text{kg pst/ha}$), and $pst_{\text{tile},ly}$ is pesticide lost in subsurface tile drainage ($\text{kg pst/ha}$). Each withdrawal is sequentially capped by the remaining layer pool mass.

### Source Code Implementation

**Classification: Modified implementation (full layer 1 thickness, unified `vf` concentration denominator, added `qtile`, drainable `ul`).**

Layer partitioning (`kd` and `zdb1`, Equations 4:3.1.2 and 4:3.2.6) is documented in [Phase Distribution of Pesticide](phase-distribution-of-pesticide.md). Mobile flow volume (`vf`), solubility-capped concentration (`co`), surface runoff scaling (`csurf = percop * co`), and sequential extractions for `surq`, `tileq`, `latq`, and `perc` execute in [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L50-L97):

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

Table 4:3-2: SWAT+ input variables that pertain to pesticide transport in solution.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\rho_b$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(ly)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $pst_{\text{sol}}$ ($\text{mg/L}$) | `pestdb(ipest_db)%solub` | [solub](../../../introduction-1/databases/pesticide.pes/solub.md) in `pesticide.pes` |
| $\beta_{\text{pst}}$ | `bsn_prm%percop` | [pest\_perc](../../../introduction-1/basin-1/parameters.bsn/pest_perc.md) in `parameters.bsn` |
| $K_{oc}$ ($\text{(mg/kg)/(mg/L)}$) | `pestdb(ipest_db)%koc` | [soil\_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| $Q_{\text{surf}}$, $Q_{\text{tile}}$, $Q_{\text{lat},ly}$, $w_{\text{perc},ly}$ (mm) | `surfq(j)`, `qtile`, `soil(j)%ly(ly)%flat`, `soil(j)%ly(ly)%prk` | Soil water fluxes; see [Section 2](../../section-2-hydrology/README.md) |
| $pst_{\text{surf}}$, $pst_{\text{tile}}$, $pst_{\text{lat}}$, $pst_{\text{perc}}$ (kg/ha) | `hpestb_d(j)%pest(k)%surq`, `%tileq`, `%latq`, `%perc` | Calculated daily in `pest_lch`; called via [Leaching](../../section-3-nutrients-pesticides/pesticides/leaching.md) |

### Related literature

Soluble pesticide extraction and leaching equations follow the CREAMS and GLEAMS formulations (Leonard and Wauchope, 1980; Leonard et al., 1987) implemented in EPIC (Williams, 1995) and SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

- Evaluates surface runoff interaction across the full thickness of soil layer 1 (`phys(1)%thick`) rather than a fixed 10 mm surface layer.
- Replaces Equation 4:3.2.10's `percop`-weighted denominator in layer 1 with Equation 4:3.2.11 (`co = xx / vf`), adds `+ 1.e-6` to `zdb1`, skips layers with pesticide mass `< 0.0001 kg/ha`, and uses drainable porosity (`phys(ly)%ul`) rather than total saturation capacity.
- Adds subsurface tile-drainage extraction (`hpestb_d(j)%pest(k)%tileq = co * qtile`) when `ly == ldrain` and `qtile > 0`.
