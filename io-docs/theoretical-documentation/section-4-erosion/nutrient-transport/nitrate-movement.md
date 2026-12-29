# Nitrate Movement

Most soil minerals carry net negative charge at normal soil pH, repelling anions such as nitrate ($\text{NO}_{3}^{-}$) from particle surfaces through anion exclusion (Jury et al., 1991). Excluding nitrate from slow-moving bound water films adjacent to mineral surfaces effectively shortens its transport path relative to total soil water (Thomas and McMahon, 1972).

Nitrate may be transported out of each soil layer by surface runoff, lateral subsurface flow, tile drainage, or vertical percolation. SWAT+ computes the mobile-water nitrate concentration in each layer and multiplies by flow volume in each pathway.

In layer $ly$, the nitrate concentration in mobile water is calculated:

$$conc_{\text{NO3,mobile}} = \frac{\text{NO3}_{ly}\left(1 - \exp\!\left[\dfrac{-w_{\text{mobile}}}{(1 - \theta_e)\,SAT_{ly}}\right]\right)}{w_{\text{mobile}}} \qquad \text{4:2.1.1}$$

where:

* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water ($\text{kg N/(ha mm)}$),
* $\text{NO3}_{ly}$ is the amount of nitrate in layer $ly$ ($\text{kg N/ha}$),
* $w_{\text{mobile}}$ is total mobile water leaving layer $ly$ on the day ($\text{mm H}_{2}\text{O}$),
* $\theta_e$ is the fraction of porosity from which anions are excluded (dimensionless), and
* $SAT_{ly}$ is total saturated water content (drainable porosity volume) of layer $ly$ ($\text{mm H}_{2}\text{O}$).

Mobile water in the top soil layer is summed across surface runoff, lateral flow, tile drainage, and vertical percolation:

$$w_{\text{mobile}} = Q_{\text{surf}} + Q_{\text{lat},1} + Q_{\text{tile},1} + w_{\text{perc},1} \qquad \text{4:2.1.2}$$

where:

* $w_{\text{mobile}}$ is total mobile water leaving layer 1 on the day ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{surf}}$ is surface runoff ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{lat},1}$ is lateral flow from layer 1 ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{tile},1}$ is tile drainage if the tile drain is located in layer 1 ($\text{mm H}_{2}\text{O}$), and
* $w_{\text{perc},1}$ is percolation out of layer 1 ($\text{mm H}_{2}\text{O}$).

Mobile water in underlying soil layers excludes surface runoff:

$$w_{\text{mobile}} = Q_{\text{lat},ly} + Q_{\text{tile},ly} + w_{\text{perc},ly} \qquad \text{4:2.1.3}$$

where:

* $w_{\text{mobile}}$ is total mobile water leaving layer $ly$ on the day ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ ($\text{mm H}_{2}\text{O}$),
* $Q_{\text{tile},ly}$ is tile drainage if the tile drain is located in layer $ly$ ($\text{mm H}_{2}\text{O}$), and
* $w_{\text{perc},ly}$ is percolation to the underlying layer ($\text{mm H}_{2}\text{O}$).

Nitrate removed in surface runoff from the first soil layer uses the nitrate percolation coefficient $\beta_{\text{NO3}}$:

$$\text{NO3}_{\text{surf}} = \beta_{\text{NO3}}\,conc_{\text{NO3,mobile}}\,Q_{\text{surf}} \qquad \text{4:2.1.4}$$

where:

* $\text{NO3}_{\text{surf}}$ is nitrate removed in surface runoff ($\text{kg N/ha}$),
* $\beta_{\text{NO3}}$ is the nitrate percolation coefficient (dimensionless),
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water ($\text{kg N/(ha mm)}$), and
* $Q_{\text{surf}}$ is surface runoff ($\text{mm H}_{2}\text{O}$).

Nitrate removed in lateral flow from each soil layer is proportional to lateral discharge:

$$\text{NO3}_{\text{lat},ly} = conc_{\text{NO3,mobile}}\,Q_{\text{lat},ly} \qquad \text{4:2.1.5}$$

where:

* $\text{NO3}_{\text{lat},ly}$ is nitrate removed in lateral flow from layer $ly$ ($\text{kg N/ha}$),
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water ($\text{kg N/(ha mm)}$), and
* $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ ($\text{mm H}_{2}\text{O}$).

When tile drainage occurs ($Q_{\text{tile}} > 0$), SWAT+ pools total nitrate and total drainable porosity from the tile drain layer downward to the bottom of the soil profile to compute mobile tile-water concentration:

$$conc_{\text{NO3,tile}} = \frac{\text{NO3}_{\text{tile,sum}}\left(1 - \exp\!\left[\dfrac{-Q_{\text{tile}}}{(1 - \theta_e)\,SAT_{\text{tile,sum}}}\right]\right)}{Q_{\text{tile}}}$$

where:

* $conc_{\text{NO3,tile}}$ is mobile tile-water nitrate concentration ($\text{kg N/(ha mm)}$),
* $\text{NO3}_{\text{tile,sum}}$ is summed nitrate mass from the tile-drained layer through the bottom soil layer ($\text{kg N/ha}$),
* $Q_{\text{tile}}$ is daily tile drainage discharge ($\text{mm H}_{2}\text{O}$),
* $\theta_e$ is the fraction of porosity from which anions are excluded (dimensionless), and
* $SAT_{\text{tile,sum}}$ is summed drainable porosity water from the tile-drained layer through the bottom soil layer ($\text{mm H}_{2}\text{O}$).

Tile nitrate loss is scaled by the tile nitrate percolation coefficient:

$$\text{NO3}_{\text{tile}} = \beta_{\text{tile}}\,conc_{\text{NO3,tile}}\,Q_{\text{tile}}$$

where:

* $\text{NO3}_{\text{tile}}$ is nitrate removed in tile flow ($\text{kg N/ha}$),
* $\beta_{\text{tile}}$ is the tile nitrate leaching percolation coefficient (dimensionless),
* $conc_{\text{NO3,tile}}$ is mobile tile-water nitrate concentration ($\text{kg N/(ha mm)}$), and
* $Q_{\text{tile}}$ is daily tile drainage discharge ($\text{mm H}_{2}\text{O}$).

Nitrate leached to the underlying layer (or out of the bottom layer as profile percolation loss) is calculated:

$$\text{NO3}_{\text{perc},ly} = conc_{\text{NO3,mobile}}\,w_{\text{perc},ly} \qquad \text{4:2.1.6}$$

where:

* $\text{NO3}_{\text{perc},ly}$ is nitrate percolating out of layer $ly$ ($\text{kg N/ha}$),
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water ($\text{kg N/(ha mm)}$), and
* $w_{\text{perc},ly}$ is percolation out of layer $ly$ ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Mobile-water nitrate concentration | 4:2.1.1–4:2.1.3 | Direct (`nut_nlch`). Adds `1.e-10` to `vv` to prevent zero division and clamps `ww` at `-80.0`. |
| Surface runoff nitrate | 4:2.1.4 | Direct (`nut_nlch`). Multiplies `co * surfq * nperco` on layer `1` and floors remaining `no3` at `0.0001` kg N/ha. |
| Lateral flow nitrate | 4:2.1.5 | Modified (`nut_nlch`). Omits `nperco` on layer `1` (both `if`/`else` branches evaluate `co * flat`). |
| Multi-layer tile nitrate | — | New in SWAT+ (`nut_nlch`). Pools `no3_sum` and `ul_sum` from `ldrain` downward, omits `-80.0` exponent guard, and overwrites `co`. |
| Vertical percolation nitrate | 4:2.1.6 | Direct (`nut_nlch`). Uses overwritten tile `co` when `jj == ldrain` and `qtile > 0.`, flooring remaining `no3` at `0.0001` kg N/ha. |

SWAT+ evaluates Equations 4:2.1.1 to 4:2.1.6 in `nut_nlch` (dispatched daily from [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L545-L546)). Layer `1` corresponds to the `10.` mm surface layer created by `soils_init` whenever the input first soil layer exceeds `19.5` mm (otherwise the input first layer is used directly). Unlike SWAT 2009 Equation 4:2.1.6, SWAT+ omits `nperco` from layer-1 lateral flow, adds optional `gwflow` aquifer-to-soil nitrate transfer, and includes multi-layer tile drainage extraction.

Before the layer loop, optional gridded groundwater-to-soil nitrate transfer is added in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L61-L66):

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L61-L66)

```fortran
      if (gw_soil_flag == 1 .and. gw_solute_flag == 1) then
        do jj = 1, soil(j)%nly
          soil1(j)%mn(jj)%no3 = soil1(j)%mn(jj)%no3 + hru_soil(j,jj,1) !kg/ha
          gwsoiln(j) = gwsoiln(j) + hru_soil(j,jj,1) !HRU total
        enddo
      endif
```

For each layer `jj`, mobile-water mixing (clamping exponent `ww` at `-80.0`) and surface runoff nitrate loss execute in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L72-L96):

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L72-L96)

```fortran
        !! add nitrate leached from layer above
        soil1(j)%mn(jj)%no3 = soil1(j)%mn(jj)%no3 + percnlyr
        if (soil1(j)%mn(jj)%no3 < 1.e-6) soil1(j)%mn(jj)%no3 = 0.0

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

Notice in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L95) (`#L95`, `#L137`, and `#L142`) that each withdrawal enforces a minimum remaining pool floor of `0.0001` kg N/ha (with `Min(..., no3)` protecting only the step subtraction). Notice also `nut_nlch` adds `1.e-10` in `vv` (`#L82`) and omits the `-80.0` guard on the tile `Exp(ww)` block (`#L111-L112`).

Tile drainage nitrate withdrawal from `ldrain` downward executes in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L99-L127):

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L99-L127)

```fortran
        if (hru(j)%lumv%ldrain == jj .and. qtile > 0.) then
          !! take no3 from tile layer and all lower layers
          !! assume rising water table will move nitrates up
          ul_sum = 0.
          no3_sum = 0.
          st_sum = 0.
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
          !! subtract tile no3 from soil layers
          tileno3_left = tileno3(j)
          do jlo = jj, soil(j)%nly
            soil1(j)%mn(jlo)%no3 = soil1(j)%mn(jlo)%no3 - tileno3_left
            if (soil1(j)%mn(jlo)%no3 < 0.) then
              tileno3_left = - soil1(j)%mn(jlo)%no3
              soil1(j)%mn(jlo)%no3 = 0.
            else
              tileno3_left = 0.
            end if
          end do
          tileno3(j) = tileno3(j) - tileno3_left
        end if
```

Lateral flow and vertical percolation nitrate fluxes execute in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L130-L149):

[`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L130-L149)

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
        ! print*, "in nut_nlch", jj, soil1(j)%mn(jj)%no3, percnlyr

        !! last layer leaches from soil profile
        if (jj == soil(j)%nly) then
          percn(j) = percnlyr
        end if
      end do
```

Notice [`nut_nlch.f90#L130-L134`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L130-L134) evaluate identical code in both branches (omitting `nperco` for layer 1), whereas in tile-drained layer `ldrain` (`qtile > 0.`), `co` was overwritten on [`nut_nlch.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L113) by the multi-layer tile concentration before lateral flow and percolation are computed at `#L130-L140`. Note also that calibrating basin-level `nperco` or `nperco_lchtile` updates `bsn_prm` without updating pre-copied `hru(:)%nut` (HRU-level `nperco_h` and `nperco_lchtile_h` are required).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $conc_{\text{NO3,mobile}}$ | `co` (from `vno3 / vv`) | Computed per layer in `nut_nlch` ($\text{kg N/(ha mm)}$) |
| $\text{NO3}_{ly}$ | `soil1(j)%mn(jj)%no3` | Layer soil nitrate mass ($\text{kg N/ha}$) |
| $w_{\text{mobile}}$ | `vv` (`prk + sro + flat + 1.e-10 [+ qtile]`) | Summed layer outflow in `nut_nlch` ($\text{mm H}_{2}\text{O}$) |
| $\theta_e$ | `soil(j)%anion_excl` | [anion\_excl](../../../introduction-1/soils/soils.sol/anion_excl.md) in `soils.sol` |
| $SAT_{ly}$ | `soil(j)%phys(jj)%ul` | Soil layer drainable porosity (`(por - wp) * thick`, $\text{mm H}_{2}\text{O}$) |
| $Q_{\text{surf}}$, $Q_{\text{lat},1}$, $Q_{\text{lat},ly}$ | `surfq(j)`, `soil(j)%ly(1)%flat`, `soil(j)%ly(jj)%flat` | HRU surface runoff and lateral flow; see [Section 2](../../section-2-hydrology/README.md) |
| $Q_{\text{tile}}$, $Q_{\text{tile},1}$, $Q_{\text{tile},ly}$ | `qtile` (when `ldrain == jj`) | HRU tile drainage; see [Chapter 2:3](../../section-2-hydrology/chapter-2-3-soil-water/README.md) |
| $w_{\text{perc},1}$, $w_{\text{perc},ly}$ | `soil(j)%ly(1)%prk`, `soil(j)%ly(jj)%prk` | Layer percolation; see [Chapter 2:3](../../section-2-hydrology/chapter-2-3-soil-water/README.md) |
| $\text{NO3}_{\text{surf}}$ | `surqno3(j)` | Calculated daily in `nut_nlch` ($\text{kg N/ha}$) |
| $\beta_{\text{NO3}}$ | `hru(j)%nut%nperco` | [n\_perc](../../../introduction-1/basin-1/parameters.bsn/n_perc.md) in `parameters.bsn` (HRU override via `nutrients.nut`) |
| $\text{NO3}_{\text{lat},ly}$ | `ssfnlyr` (accumulated into `latno3(j)`) | Calculated daily per layer in `nut_nlch` ($\text{kg N/ha}$) |
| $conc_{\text{NO3,tile}}$ | `co` (from `vno3 / qtile` in tile block) | Computed across `ldrain..nly` in `nut_nlch` ($\text{kg N/(ha mm)}$) |
| $\text{NO3}_{\text{tile,sum}}$, $SAT_{\text{tile,sum}}$ | `no3_sum`, `ul_sum` | Summed from `ldrain` to `nly` in `nut_nlch` ($\text{kg N/ha}$, $\text{mm H}_{2}\text{O}$) |
| $\text{NO3}_{\text{tile}}$ | `tileno3(j)` | Calculated daily in `nut_nlch` ($\text{kg N/ha}$) |
| $\beta_{\text{tile}}$ | `hru(j)%nut%nperco_lchtile` | [nperco\_lchtile](../../../introduction-1/basin-1/parameters.bsn/nperco_lchtile.md) in `parameters.bsn` |
| $\text{NO3}_{\text{perc},ly}$ | `percnlyr` (`percn(j)` for bottom layer) | Calculated daily per layer in `nut_nlch` ($\text{kg N/ha}$) |

### Changes from SWAT 2009

SWAT+ keeps Equations 4:2.1.1 to 4:2.1.6 (`4:2.1.2`–`4:2.1.5` and `4:2.1.8` in SWAT 2009, renumbered sequentially here), removes `nperco` from layer-1 lateral flow (leaving both branches of SWAT 2009 `4:2.1.6`/`4:2.1.7` identical), operates on `soil(j)%phys(1)` (split to 10 mm by `soils_init` when the input first layer exceeds 19.5 mm), adds multi-layer tile drainage nitrate extraction (`ldrain` downward with `nperco_lchtile`), and adds `gwflow` aquifer-to-soil nitrate input.

### Related literature

* Jury, W. A., W. R. Gardner, and W. H. Gardner. (1991). *Soil physics* (5th ed.). John Wiley & Sons.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.1, Eqs. 4:2.1.2–4:2.1.8. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Thomas, G. W., and M. McMahon. (1972). *The relation between soil characteristics, water movement and nitrate concentration of ground water*. University of Kentucky Water Resources Institute, Research Report No. 52.
