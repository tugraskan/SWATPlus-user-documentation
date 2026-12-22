# Actual Growth

On each day of active, non-dormant growth, SWAT+ reduces potential growth by a plant growth factor. Only the most severe stress counts, so the stresses are not added together:

$$
\gamma_{\text{reg}} = 1 - \max(wstrs,\,tstrs,\,nstrs,\,pstrs,\,astrs,\,sstrs) \qquad \text{5:3.2.1}
$$

where:

- $\gamma_{\text{reg}}$ is the plant growth factor (dimensionless, 0 to 1).
- $wstrs$ is the water stress for a given day (dimensionless).
- $tstrs$ is the temperature stress for a given day (dimensionless).
- $nstrs$ is the nitrogen stress for a given day (dimensionless).
- $pstrs$ is the phosphorus stress for a given day (dimensionless).
- $astrs$ is the aeration stress for a given day (dimensionless).
- $sstrs$ is the salinity stress for a given day (dimensionless).

Salinity stress applies only when salts are simulated. As an option, it can instead multiply the growth factor after the other stresses have been compared.

The potential daily biomass (see [Biomass Production](../../optimal-growth/potential-growth/biomass-production/README.md)) is multiplied by this factor:

$$
\Delta bio_{\text{act}} = \Delta bio \cdot \gamma_{\text{reg}} \qquad \text{5:3.2.2}
$$

where:

- $\Delta bio_{\text{act}}$ is actual daily biomass increase ($\text{kg/ha}$).
- $\Delta bio$ is the potential daily increase in total plant biomass (kg/ha).
- $\gamma_{\text{reg}}$ is the plant growth factor (dimensionless, 0 to 1).

Leaf area responds to water stress alone. The potential increment (see [Canopy Cover and Height](../../optimal-growth/potential-growth/canopy-cover-and-height.md)) is multiplied by the square root of the water stress factor:

$$
\Delta LAI_{\text{act},i} = \Delta LAI_i\,\sqrt{1 - wstrs} \qquad \text{5:3.2.3}
$$

where:

- $\Delta LAI_{\text{act},i}$ is the actual leaf area index added on day $i$ (dimensionless).
- $\Delta LAI_i$ is the potential leaf area index added on day $i$ (dimensionless).
- $wstrs$ is the water stress for a given day (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.2.1 Plant growth factor | $\gamma_{\text{reg}} = 1 - \max(wstrs,\,tstrs,\,nstrs,\,pstrs,\,astrs,\,sstrs)$ | **Extended in `pl_biomass_gro`**: takes the minimum of six satisfaction factors, or five times `strss` when `salt_effect == 1` |
| 5:3.2.2 Actual biomass increase | $\Delta bio_{\text{act}} = \Delta bio \cdot \gamma_{\text{reg}}$ | **Exact match in `pl_biomass_gro`** |
| 5:3.2.3 Actual leaf area increase | $\Delta LAI_{\text{act},i} = \Delta LAI_i\,\sqrt{1 - wstrs}$ | **Modified in `pl_leaf_gro`**: scaled by `Sqrt(strsw)` instead of the overall growth factor |

Combining `strsw`, `strst`, `strsn`, `strsp`, `strsa`, and optional `strss` into `reg` (Equation 5:3.2.1, written as `Min` of satisfaction factors `1 - stress`), scaling `bioday * reg` into `pl_mass_up%m` (Equation 5:3.2.2), and computing net carbon gain (`0.42 * m`) execute in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L128-L152):

```fortran
          if(salt_effect == 1) then !salinity stress applied after other stresses
            pcom(j)%plstr(ipl)%reg = Min(pcom(j)%plstr(ipl)%strsw, pcom(j)%plstr(ipl)%strst,      &
                                         pcom(j)%plstr(ipl)%strsn, pcom(j)%plstr(ipl)%strsp,      &
                                         pcom(j)%plstr(ipl)%strsa)
            !! reduce predicted biomass due to salt stress on plant (rtb salt)
            if(cs_db%num_salts > 0) then
              pcom(j)%plstr(ipl)%reg = pcom(j)%plstr(ipl)%reg * pcom(j)%plstr(ipl)%strss
            endif
          else
            pcom(j)%plstr(ipl)%reg = Min(pcom(j)%plstr(ipl)%strsw, pcom(j)%plstr(ipl)%strst,      &
                                         pcom(j)%plstr(ipl)%strsn, pcom(j)%plstr(ipl)%strsp,      &
                                         pcom(j)%plstr(ipl)%strsa, pcom(j)%plstr(ipl)%strss)
          endif
          if (pcom(j)%plstr(ipl)%reg < 0.) pcom(j)%plstr(ipl)%reg = 0.
          if (pcom(j)%plstr(ipl)%reg > 1.) pcom(j)%plstr(ipl)%reg = 1.

          pl_mass_up%m = bioday * pcom(j)%plstr(ipl)%reg
          pl_mass_up%c = 0.42 * pl_mass_up%m
          hpw_d(j)%bm_grow = hpw_d(j)%bm_grow + pl_mass_up%m
          hpw_d(j)%c_gro = hpw_d(j)%c_gro + pl_mass_up%c

          !! increase in plant c
          if (bsn_cc%cswat == 2 ) then
            hpc_d(j)%npp_c = hpc_d(j)%npp_c + pl_mass_up%c
          end if
```

The leaf area increment is not scaled by `reg`. [`pl_leaf_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_gro.f90#L142-L143) uses the water factor `strsw` only (Equation 5:3.2.3):

```fortran
            deltalai = ff * laimax * (1.0 - Exp(5.0 * (pcom(j)%plg(ipl)%lai - laimax))) * Sqrt(pcom(j)%plstr(ipl)%strsw)
            !! adjust lai increment for plant competition
```

Two basin settings of [`nostress`](../../../../introduction-1/basin-1/codes.bsn/nostress.md) override the factors before `reg` is evaluated. In [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L107-L120), a value of `1` removes all six stresses and a value of `2` removes only the nutrient stresses:

```fortran
          if (bsn_cc%nostress == 1) then
            pcom(j)%plstr(ipl)%strsw = 1.
            pcom(j)%plstr(ipl)%strst = 1.
            pcom(j)%plstr(ipl)%strsn = 1.
            pcom(j)%plstr(ipl)%strsp = 1.
            pcom(j)%plstr(ipl)%strsa = 1.
            pcom(j)%plstr(ipl)%strss = 1. !rtb salt
          end if

          !! code to turn off nutrient plant stress only
          if (bsn_cc%nostress == 2) then
            pcom(j)%plstr(ipl)%strsn = 1.
            pcom(j)%plstr(ipl)%strsp = 1.
          end if
```

Finally, [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L154-L159) accumulates the complement of each factor as seasonal stress days:

```fortran
          !! sum plant stresses
          pcom(j)%plstr(ipl)%sum_w = pcom(j)%plstr(ipl)%sum_w + (1. - pcom(j)%plstr(ipl)%strsw)
          pcom(j)%plstr(ipl)%sum_tmp = pcom(j)%plstr(ipl)%sum_tmp + (1.-pcom(j)%plstr(ipl)%strst)
          pcom(j)%plstr(ipl)%sum_n = pcom(j)%plstr(ipl)%sum_n + (1. - pcom(j)%plstr(ipl)%strsn)
          pcom(j)%plstr(ipl)%sum_p = pcom(j)%plstr(ipl)%sum_p + (1. - pcom(j)%plstr(ipl)%strsp)
          pcom(j)%plstr(ipl)%sum_a = pcom(j)%plstr(ipl)%sum_a + (1. - pcom(j)%plstr(ipl)%strsa)
```

Community averages of the stresses for output are computed in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L460-L479). The salinity average `strss_av` is summed there but, unlike the others, is not divided by the number of growing plants.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\gamma_{\text{reg}}$ ($0\text{--}1$) | `pcom(j)%plstr(ipl)%reg` | Minimum of `strsw`, `strst`, `strsn`, `strsp`, `strsa`, and `strss` (or `* strss` when `salt_effect == 1`) |
| $\Delta bio_{\text{act}}$ ($\text{kg/ha}$) | `pl_mass_up%m` | `bioday * reg`, adding `0.42 * m` to plant C |
| $wstrs$, $tstrs$, $nstrs$, $pstrs$, $astrs$, $sstrs$ | `1. -` `strsw`, `strst`, `strsn`, `strsp`, `strsa`, `strss` | Stored as satisfaction factors in `pcom(j)%plstr(ipl)`; see [Growth Constraints](../growth-constraints/README.md) |
| $\Delta bio$ (kg/ha) | `bioday` | Potential increase in `pl_biomass_gro` |
| $\Delta LAI_i$, $\Delta LAI_{\text{act},i}$ | `ff * laimax * (1.0 - Exp(...))`, `deltalai` | Computed in one statement in `pl_leaf_gro` |

### Changes from SWAT 2009

SWAT+ incorporates soil aeration stress (`strsa`) and optional salinity stress (`strss`, either inside `Min` or multiplied post-`Min`) into `reg` and tracks a `0.42` biomass-to-carbon gain for Century carbon (`cswat == 2`) and plant output totals. Leaf area growth is reduced by the square root of the water stress factor alone, where SWAT 2009 used the square root of the overall growth factor.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.2, Eqs. 5:3.2.1–5:3.2.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
