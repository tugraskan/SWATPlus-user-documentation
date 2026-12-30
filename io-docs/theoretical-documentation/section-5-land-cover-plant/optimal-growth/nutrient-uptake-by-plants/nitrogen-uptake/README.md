# Nitrogen Uptake

Plant nitrogen uptake is controlled by the plant nitrogen equation. The plant nitrogen equation calculates the fraction of nitrogen in the plant biomass as a function of growth stage given optimal growing conditions.

$$fr_N = \left(fr_{N,1} - fr_{N,3}\right)\,\left[1 - \frac{fr_{\text{PHU}}}{fr_{\text{PHU}} + \exp(n_1 - n_2\,fr_{\text{PHU}})}\right] + fr_{N,3} \qquad \text{5:2.3.1}$$

where:

- $fr_N$ is the fraction of nitrogen in the plant biomass on a given day
- $fr_{N,1}$ is the normal fraction of nitrogen in the plant biomass at emergence
- $fr_{N,3}$ is the normal fraction of nitrogen in the plant biomass at maturity
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated for the plant on a given day in the growing season
- $n_1$ and $n_2$ are shape coefficients

For perennials, including trees, the age of the plant relative to the number of years needed for full development is used in place of $fr_{\text{PHU}}$, so the fraction changes from year to year instead of during the season.

The shape coefficients are calculated by solving equation 5:2.3.1 using two known points, $(fr_{N,2}, fr_{\text{PHU},50\%})$ and $(fr_{N,3}, fr_{\text{PHU},100\%})$:

$$n_1 = \ln\!\left[\frac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] + n_2\,fr_{\text{PHU},50\%} \qquad \text{5:2.3.2}$$

where:

- $n_1$ and $n_2$ are the first and second shape coefficients
- $fr_{N,1}$, $fr_{N,2}$, and $fr_{N,3}$ are the normal fractions of nitrogen in the plant biomass at emergence, 50% maturity, and maturity
- $fr_{\text{PHU},50\%}$ is the fraction of potential heat units at 50% maturity (0.5)

$$n_2 = \frac{\ln\!\left[\dfrac{fr_{\text{PHU},50\%}}{1 - \dfrac{fr_{N,2} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},50\%}\right] - \ln\!\left[\dfrac{fr_{\text{PHU},100\%}}{1 - \dfrac{fr_{N,\sim 3} - fr_{N,3}}{fr_{N,1} - fr_{N,3}}} - fr_{\text{PHU},100\%}\right]}{fr_{\text{PHU},100\%} - fr_{\text{PHU},50\%}} \qquad \text{5:2.3.3}$$

where:

- $n_2$ is the second shape coefficient
- $fr_{N,\sim 3}$ is the normal fraction of nitrogen in the plant biomass near maturity
- $fr_{\text{PHU},100\%}$ is the fraction of potential heat units at maturity (1.0)

The normal fraction of nitrogen near maturity, $fr_{N,\sim 3}$, is used in equation 5:2.3.3 to ensure that the denominator term does not equal 1. The model assumes $(fr_{N,\sim 3} - fr_{N,3}) = 0.00001$.

To determine the mass of nitrogen that should be stored in the plant biomass on a given day, the nitrogen fraction is multiplied by the total plant biomass:

$$bio_{N,\text{opt}} = fr_N \cdot bio \qquad \text{5:2.3.4}$$

where:

- $bio_{N,\text{opt}}$ is the optimal mass of nitrogen stored in plant material for the current growth stage (kg N/ha)
- $fr_N$ is the optimal fraction of nitrogen in the plant biomass for the current growth stage
- $bio$ is the total plant biomass on a given day (kg/ha)

Originally, SWAT calculated the plant nitrogen demand for a given day by taking the difference between the nitrogen content of the plant biomass expected for the plant's growth stage and the actual nitrogen content. This method was found to calculate an excessive nitrogen demand immediately after a cutting (i.e. harvest operation). The equation used to calculate plant nitrogen demand is now:

$$N_{\text{up}} = \min\!\begin{cases} bio_{N,\text{opt}} - bio_N \\ 4\,fr_{N,3}\,\Delta bio \end{cases} \qquad \text{5:2.3.5}$$

where:

- $N_{\text{up}}$ is the potential nitrogen uptake (kg N/ha)
- $bio_{N,\text{opt}}$ is the optimal mass of nitrogen for the current growth stage (kg N/ha)
- $bio_N$ is the actual mass of nitrogen stored in plant material (kg N/ha)
- $fr_{N,3}$ is the normal fraction of nitrogen in the plant biomass at maturity
- $\Delta bio$ is the potential increase in total plant biomass on a given day (kg/ha)

The depth distribution of nitrogen uptake is calculated with the function:

$$N_{\text{up},z} = \frac{N_{\text{up}}}{1 - \exp(-\beta_n)}\,\left[1 - \exp\!\left(-\beta_n\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.3.6}$$

where:

- $N_{\text{up},z}$ is the potential nitrogen uptake from the soil surface to depth $z$ (kg N/ha)
- $N_{\text{up}}$ is the potential nitrogen uptake (kg N/ha)
- $\beta_n$ is the nitrogen uptake distribution parameter
- $z$ is the depth from the soil surface (mm)
- $z_{\text{root}}$ is the depth of root development in the soil (mm)

Equation 5:2.3.6 is similar in form to the depth distribution for [water uptake](../../water-uptake-by-plants/README.md). The potential nitrogen uptake for a soil layer is calculated by solving equation 5:2.3.6 for the depth at the upper and lower boundaries of the soil layer and taking the difference:

$$N_{\text{up},ly} = N_{\text{up},zl} - N_{\text{up},zu} \qquad \text{5:2.3.7}$$

where:

- $N_{\text{up},ly}$ is the potential nitrogen uptake for layer $ly$ (kg N/ha)
- $N_{\text{up},zl}$ is the potential nitrogen uptake from the soil surface to the lower boundary of the soil layer (kg N/ha)
- $N_{\text{up},zu}$ is the potential nitrogen uptake from the soil surface to the upper boundary of the soil layer (kg N/ha)

Root density is greatest near the surface, and nitrogen uptake in the upper portion of the soil will be greater than in the lower portion. The depth distribution of nitrogen uptake is controlled by $\beta_n$, the nitrogen uptake distribution parameter, a variable users are allowed to adjust. Figure 5:2-4 illustrates nitrogen uptake as a function of depth for four different uptake distribution parameter values.

Nitrogen removed from the soil by plants is taken from the nitrate pool. The importance of the nitrogen uptake distribution parameter lies in its control over the maximum amount of nitrate removed from the upper layers. Because the top 10 mm of the soil profile interacts with surface runoff, the nitrogen uptake distribution parameter will influence the amount of nitrate available for transport in surface runoff. The model allows lower layers in the root zone to fully compensate for lack of nitrate in the upper layers, so there should not be significant changes in nitrogen stress with variation in the value used for $\beta_n$.

The actual amount of nitrogen removed from a soil layer is calculated:

$$N_{\text{actualup},ly} = \min\!\left[N_{\text{up},ly} + N_{\text{demand}},\,NO3_{ly}\right] \qquad \text{5:2.3.8}$$

where:

- $N_{\text{actualup},ly}$ is the actual nitrogen uptake for layer $ly$ (kg N/ha)
- $N_{\text{up},ly}$ is the potential nitrogen uptake for layer $ly$ (kg N/ha)
- $N_{\text{demand}}$ is the nitrogen uptake demand not met by overlying soil layers (kg N/ha)
- $NO3_{ly}$ is the nitrate content of soil layer $ly$ (kg NO₃-N/ha)

![Figure 5:2-4: Depth distribution of nitrogen uptake](../../../../../.gitbook/assets/og4.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Optimal nitrogen fraction | 5:2.3.1 | Implemented; perennials use plant age |
| Shape coefficients | 5:2.3.2, 5:2.3.3 | Implemented once for each plant at startup |
| Optimal nitrogen mass | 5:2.3.4 | Implemented |
| Demand | 5:2.3.5 | Implemented |
| Depth distribution | 5:2.3.6, 5:2.3.7 | Implemented, with the root depth extended to the bottom of its layer; see known implementation issues below |
| Actual uptake | 5:2.3.8 | Implemented; see known implementation issues below |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_N$ | `pcom(j)%plm(ipl)%n_fr` | Calculated in `pl_nupd` |
| $fr_{N,1}$, $fr_{N,2}$, $fr_{N,3}$ | `pltnfr1`, `pltnfr2`, `pltnfr3` | [frac_n_em](../../../../../introduction-1/databases/plants.plt/frac_n_em.md), [frac_n_50](../../../../../introduction-1/databases/plants.plt/frac_n_50.md), [frac_n_mat](../../../../../introduction-1/databases/plants.plt/frac_n_mat.md) |
| $fr_{N,\sim 3}$ | `fr_N,3 + 0.00001` | Built-in |
| $fr_{\text{PHU}}$ | `matur_frac` | Heat unit fraction, or plant age for perennials |
| $fr_{\text{PHU},50\%}$, $fr_{\text{PHU},100\%}$ | `0.5`, `1.0` | Built-in |
| $n_1$, $n_2$ | `plcp(idp)%nup1`, `nup2` | Fitted in `plantparm_init` |
| $bio_{N,\text{opt}}$, $bio$ | `un2(ipl)`, `pl_mass(j)%tot(ipl)%m` | Calculated in `pl_nupd` |
| $bio_N$ | `pl_mass(j)%tot(ipl)%n` | Plant nitrogen |
| $N_{\text{up}}$ | `uno3d(ipl)` | Demand |
| $\Delta bio$ | `bioday` | [Potential daily biomass](../../potential-growth/biomass-production/README.md) |
| $\beta_n$ | `bsn_prm%n_updis` | [n_uptake](../../../../../introduction-1/basin-1/parameters.bsn/n_uptake.md); 20 when left at zero |
| $z$, $z_{\text{root}}$ | `soil_depth`, `root_depth` | Layer bottom, and the bottom of the deepest rooted layer |
| $N_{\text{up},z}$, $N_{\text{up},zl}$ | `unmx` | Calculated in `pl_nup` |
| $N_{\text{up},zu}$, $N_{\text{up},ly}$, $N_{\text{demand}}$ | contained in `unmx - nplnt(j)` | Not stored separately |
| $N_{\text{actualup},ly}$ | `uno3l` | Calculated in `pl_nup` |
| $NO3_{ly}$ | `soil1(j)%mn(l)%no3` | Layer nitrate |

**Shape coefficients.** If the three database fractions do not decrease, they are adjusted before fitting. [plantparm_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L66-L74):

```fortran
          if (pldb(ic)%pltnfr1 - pldb(ic)%pltnfr2 < .0001)                  &
                         pldb(ic)%pltnfr2 = pldb(ic)%pltnfr1 - .0001
          if (pldb(ic)%pltnfr2 - pldb(ic)%pltnfr3 < .0001)                  &
                         pldb(ic)%pltnfr3 = .75 * pldb(ic)%pltnfr3
          b1 = pldb(ic)%pltnfr1 - pldb(ic)%pltnfr3   !!normalize N fractions
          b2 = 1. - (pldb(ic)%pltnfr2 - pldb(ic)%pltnfr3) / b1
          b3 = 1. - .00001 / b1
!!        determine shape parameters for plant nitrogen uptake equation
          call ascrv(b2, b3, 0.5, 1.0, plcp(ic)%nup1, plcp(ic)%nup2)
```

**Optimal fraction and demand.** The optimal mass is not allowed to fall below the nitrogen already in the plant. [pl_nupd.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nupd.f90#L46-L58):

```fortran
      if (pldb(idp)%typ == "perennial") then
        matur_frac = float(pcom(j)%plcur(ipl)%curyr_mat) / float(pldb(idp)%mat_yrs)
      else  !annuals
        matur_frac = pcom(j)%plcur(ipl)%phuacc
      end if

      pcom(j)%plm(ipl)%n_fr = (pldb(idp)%pltnfr1 - pldb(idp)%pltnfr3) *             &
          (1. - matur_frac / (matur_frac + Exp(plcp(idp)%nup1 - plcp(idp)%nup2 *    &
          matur_frac))) + pldb(idp)%pltnfr3

      un2(ipl) = pcom(j)%plm(ipl)%n_fr * pl_mass(j)%tot(ipl)%m
      if (un2(ipl) < pl_mass(j)%tot(ipl)%n) un2(ipl) = pl_mass(j)%tot(ipl)%n
      uno3d(ipl) = un2(ipl) - pl_mass(j)%tot(ipl)%n
```

**Community share and growth limit.** When the community demand exceeds the nitrate in the profile, each plant gets a share factor, applied later to its uptake. [pl_biomass_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L72-L76):

```fortran
          if (uno3d_tot > sum_no3) then
            rto_no3 = uno3d(ipl) / uno3d_tot
          else
            rto_no3 = 1.
          end if
```

The second limit of equation 5:2.3.5 follows. [pl_biomass_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L83):

```fortran
          uno3d(ipl) = Min(4. * pldb(idp)%pltnfr3 * bioday, uno3d(ipl))
```

**Root depth used.** [pl_nup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L68-L76):

```fortran
      root_depth = max (10.1, pcom(j)%plg(ipl)%root_dep)
      soil_depth = 0.
      do l = 1, soil(j)%nly
        soil_depth = soil(j)%phys(l)%d
        if (root_depth < soil_depth) then
          root_depth = soil(j)%phys(l)%d
          exit
        end if
      end do
```

**Layer uptake.** [pl_nup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L78-L82):

```fortran
      do l = 1, soil(j)%nly
        soil_depth = soil(j)%phys(l)%d
        if (root_depth < soil_depth) exit
        unmx = uno3d(ipl) * rto_no3 * (1. - Exp(-bsn_prm%n_updis * soil_depth / root_depth)) / uptake%n_norm
        uno3l = Min(unmx - nplnt(j), soil1(j)%mn(l)%no3)
```

The amount is [removed from the layer's nitrate](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L84-L85). The total, with any [fixed nitrogen](nitrogen-fixation.md), is [added to the plant](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L95-L100) and divided between roots and aboveground parts by the root fraction.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Root nitrogen counted twice:** The uptake routine adds the root share to the roots, and the daily partitioning step then adds the same uptake to the organs again, including the roots ([`pl_partition.f90#L106-L142`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L106-L142)) (from source reading).
* **Uptake total shared between plants:** The running uptake total, `nplnt`, is reset once a day ([`sim_initday.f90#L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sim_initday.f90#L59)), not for each plant. A second plant therefore starts from the first plant's uptake: the soil loses only the difference, or gains nitrate back, while the plant is credited with the whole running total. If two plants take 2 and 1 kg N/ha, the soil loses 1 and the plants gain 3. The same total is used in the [nitrogen stress](../../../actual-growth/growth-constraints/nitrogen-stress.md) ratio, so a plant processed later can appear better supplied than it is (from source reading).
* **Calibrating the distribution parameter:** The denominator of equation 5:2.3.6 is calculated before calibration and is not updated when `n_updis` is calibrated ([`basin_prm_default.f90#L56`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L56)). The difference is negligible for values near the default (from source reading).

</details>

### Changes from SWAT 2009

- Perennials use plant age instead of the season's heat units for the optimal nitrogen fraction.
- The root depth used for uptake reaches to the bottom of the deepest rooted layer.
- When several plants compete for too little nitrate, their demands are shared out.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.3.1, Equations 5:2.3.1–5:2.3.8, pp. 330–333. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=356)
