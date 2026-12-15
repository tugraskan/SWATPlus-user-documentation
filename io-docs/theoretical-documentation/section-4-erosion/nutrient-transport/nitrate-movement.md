# Nitrate Movement

Most soil minerals carry net negative charge at normal soil pH, repelling anions such as nitrate ($\text{NO}_{3}^{-}$) from particle surfaces through anion exclusion (Jury et al., 1991). Excluding nitrate from slow-moving bound water films adjacent to mineral surfaces effectively shortens its transport path relative to total soil water (Thomas and McMahon, 1972).

Nitrate may be transported out of each soil layer by surface runoff, lateral subsurface flow, tile drainage, or vertical percolation. SWAT+ computes the mobile-water nitrate concentration in each layer and multiplies by flow volume in each pathway.

In layer $ly$, the nitrate concentration in mobile water is calculated:

$$conc_{\text{NO3,mobile}} = \frac{\text{NO3}_{ly}\left(1 - \exp\!\left[\dfrac{-w_{\text{mobile}}}{(1 - \theta_e)\,SAT_{ly}}\right]\right)}{w_{\text{mobile}}} \qquad \text{4:2.1.2}$$

where:
* $conc_{\text{NO3,mobile}}$ is the concentration of nitrate in mobile water ($\text{kg N/(ha mm)}$),
* $\text{NO3}_{ly}$ is the amount of nitrate in layer $ly$ ($\text{kg N/ha}$),
* $w_{\text{mobile}}$ is total mobile water leaving layer $ly$ on the day ($\text{mm H}_{2}\text{O}$),
* $\theta_e$ is the fraction of porosity from which anions are excluded (dimensionless),
* $SAT_{ly}$ is total saturated water content (porosity volume) of layer $ly$ ($\text{mm H}_{2}\text{O}$).

Mobile water in the top soil layer and in underlying layers is summed across active pathways:

$$w_{\text{mobile}} = Q_{\text{surf}} + Q_{\text{lat},1} + Q_{\text{tile},1} + w_{\text{perc},1} \qquad \text{4:2.1.3}$$

$$w_{\text{mobile}} = Q_{\text{lat},ly} + Q_{\text{tile},ly} + w_{\text{perc},ly} \qquad \text{4:2.1.4}$$

where $Q_{\text{surf}}$ is surface runoff ($\text{mm H}_{2}\text{O}$), $Q_{\text{lat},ly}$ is lateral flow from layer $ly$ ($\text{mm H}_{2}\text{O}$), $Q_{\text{tile},ly}$ is tile drainage if the tile drain is located in layer $ly$ ($\text{mm H}_{2}\text{O}$), and $w_{\text{perc},ly}$ is percolation to the underlying layer ($\text{mm H}_{2}\text{O}$).

Nitrate removed in surface runoff from the first soil layer uses the nitrate percolation coefficient $\beta_{\text{NO3}}$:

$$\text{NO3}_{\text{surf}} = \beta_{\text{NO3}}\,conc_{\text{NO3,mobile}}\,Q_{\text{surf}} \qquad \text{4:2.1.5}$$

where $\text{NO3}_{\text{surf}}$ is nitrate removed in surface runoff ($\text{kg N/ha}$) and $\beta_{\text{NO3}}$ is the nitrate percolation coefficient (dimensionless).

Nitrate removed in lateral flow from each soil layer is proportional to lateral discharge:

$$\text{NO3}_{\text{lat},ly} = conc_{\text{NO3,mobile}}\,Q_{\text{lat},ly} \qquad \text{4:2.1.7}$$

where $\text{NO3}_{\text{lat},ly}$ is nitrate removed in lateral flow from layer $ly$ ($\text{kg N/ha}$).

When tile drainage occurs ($Q_{\text{tile}} > 0$), SWAT+ pools total nitrate and total porosity from the tile drain layer downward to the bottom of the soil profile to compute mobile tile-water concentration:

$$conc_{\text{NO3,tile}} = \frac{\text{NO3}_{\text{tile,sum}}\left(1 - \exp\!\left[\dfrac{-Q_{\text{tile}}}{(1 - \theta_e)\,SAT_{\text{tile,sum}}}\right]\right)}{Q_{\text{tile}}}$$

$$\text{NO3}_{\text{tile}} = \beta_{\text{tile}}\,conc_{\text{NO3,tile}}\,Q_{\text{tile}}$$

where $conc_{\text{NO3,tile}}$ is mobile tile-water nitrate concentration ($\text{kg N/(ha mm)}$), $\text{NO3}_{\text{tile,sum}}$ and $SAT_{\text{tile,sum}}$ are summed nitrate mass ($\text{kg N/ha}$) and porosity water ($\text{mm H}_{2}\text{O}$) from the drained layer through the bottom layer, $\text{NO3}_{\text{tile}}$ is nitrate removed in tile flow ($\text{kg N/ha}$), and $\beta_{\text{tile}}$ is the tile nitrate leaching percolation coefficient (dimensionless).

Nitrate leached to the underlying layer (or out of the bottom layer as profile percolation loss) is calculated:

$$\text{NO3}_{\text{perc},ly} = conc_{\text{NO3,mobile}}\,w_{\text{perc},ly} \qquad \text{4:2.1.8}$$

where $\text{NO3}_{\text{perc},ly}$ is nitrate percolating out of layer $ly$ ($\text{kg N/ha}$).

### Source Code Implementation

**Classification: Modified.** SWAT+ evaluates Equations 4:2.1.2 to 4:2.1.8 in `nut_nlch` (dispatched daily from `hru_control`; see [Nitrogen Leaching](../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.8-leaching.md)). Unlike SWAT 2009 Equation 4:2.1.6, SWAT+ omits $\beta_{\text{NO3}}$ (`nperco`) from layer-1 lateral flow (`L130-L134` both compute `co * flat`), uses the full first soil layer (`phys(1)%ul`) rather than a 10 mm surface layer, adds optional `gwflow` aquifer-to-soil nitrate transfer (`L61-L66`), and includes multi-layer tile drainage extraction (`L99-L127`).

Before the layer loop, optional gridded groundwater-to-soil nitrate transfer is added in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L61-L66):

```fortran
      if (gw_soil_flag == 1 .and. gw_solute_flag == 1) then
        do jj = 1, soil(j)%nly
          soil1(j)%mn(jj)%no3 = soil1(j)%mn(jj)%no3 + hru_soil(j,jj,1) !kg/ha
          gwsoiln(j) = gwsoiln(j) + hru_soil(j,jj,1) !HRU total
        enddo
      endif
```

For each layer `jj`, mobile-water mixing (clamping exponent `ww` at `-80.0`) and surface runoff nitrate loss execute in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L72-L96):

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

Notice in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L95) (`#L95`, `#L137`, and `#L142`) that each withdrawal enforces a minimum remaining pool floor of `0.0001 kg N/ha` (with `Min(..., no3)` protecting only the step subtraction). Notice also `nut_nlch` has a `1.e-10` addition in `vv` (`L82`) and omits the `-80.0` guard on the tile `Exp(ww)` block below.

Tile drainage nitrate withdrawal from `ldrain` downward executes in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L99-L127):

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

Note on lines 112–130 of `nut_nlch`: the tile-drainage block overwrites local `co` with the multi-layer tile concentration `vno3 / qtile` BEFORE lines 130–149 compute lateral flow (`ssfnlyr`) and percolation (`percnlyr`) for tile-drained layer `jj = ldrain`.

Lateral flow and vertical percolation nitrate fluxes execute in [`nut_nlch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nlch.f90#L130-L149):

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

Notice lines 130–134 evaluate identical code in both branches (omitting `nperco` for layer 1), whereas in tile-drained layer `ldrain` (`qtile > 0.`), `co` was overwritten on line 113 by the multi-layer tile concentration.

Table 4:2-1: SWAT+ input variables that pertain to nitrate transport.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\theta_e$ | `soil(j)%anion_excl` | [anion\_excl](../../../introduction-1/soils/soils.sol/anion_excl.md) in `soils.sol` |
| $\beta_{\text{NO3}}$ | `hru(j)%nut%nperco` | [n\_perc](../../../introduction-1/basin-1/parameters.bsn/n_perc.md) in `parameters.bsn` (HRU override via `nutrients.nut`) |
| $\beta_{\text{tile}}$ | `hru(j)%nut%nperco_lchtile` | [nperco\_lchtile](../../../introduction-1/basin-1/parameters.bsn/nperco_lchtile.md) in `parameters.bsn` |
| $\text{NO3}_{ly}$ (kg N/ha) | `soil1(j)%mn(jj)%no3` | Layer soil nitrate mass |
| $SAT_{ly}$ (mm) | `soil(j)%phys(jj)%ul` | Soil layer drainable porosity (`(por - wp) * thick`) |
| $Q_{\text{surf}}$, $Q_{\text{lat},ly}$, $Q_{\text{tile}}$, $w_{\text{perc},ly}$ | `surfq(j)`, `soil(j)%ly(jj)%flat`, `qtile`, `soil(j)%ly(jj)%prk` | HRU water fluxes; see [Section 2](../../section-2-hydrology/README.md) |
| $\text{NO3}_{\text{surf}}$, $\text{NO3}_{\text{tile}}$, $\text{NO3}_{\text{lat}}$, $\text{NO3}_{\text{perc}}$ | `surqno3(j)`, `tileno3(j)`, `latno3(j)`, `percn(j)` | Calculated daily in `nut_nlch` |

### Related literature

Jury et al. (1991) and Thomas and McMahon (1972) describe anion exclusion in soils, and Neitsch et al. (2011) document the mobile-water mixing equation (Equations 4:2.1.2 to 4:2.1.8).

### Changes from SWAT 2009

SWAT+ keeps Equations 4:2.1.2 to 4:2.1.8, removes `nperco` from layer-1 lateral flow (leaving both branches of SWAT 2009 `4:2.1.6`/`4:2.1.7` identical), operates on the full first soil layer (`phys(1)%ul`), adds multi-layer tile drainage nitrate extraction (`ldrain` downward with `nperco_lchtile`), and adds `gwflow` aquifer-to-soil nitrate input.
