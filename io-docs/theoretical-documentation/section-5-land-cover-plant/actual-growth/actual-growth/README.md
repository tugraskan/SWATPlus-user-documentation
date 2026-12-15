# Actual Growth

On each day of active, non-dormant growth, SWAT+ combines daily environmental stress factors into the plant growth regulation factor $\gamma_{\text{reg}}$ ($0.0\text{--}1.0$):

$$\gamma_{\text{reg}} = 1 - \max(wstrs,\,tstrs,\,nstrs,\,pstrs) \qquad \text{5:3.2.3}$$

where $wstrs$ is daily water stress, $tstrs$ is daily temperature stress, $nstrs$ is daily nitrogen stress, and $pstrs$ is daily phosphorus stress. In SWAT+, $\gamma_{\text{reg}}$ also includes soil aeration stress and optional soil salinity stress (applied either inside the minimum of satisfaction factors or multiplicatively after the minimum when optional salinity effect scaling is enabled).

Actual daily total plant biomass increment scales potential daily biomass $\Delta bio$ (Equation 5:2.1.2) by $\gamma_{\text{reg}}$:

$$\Delta bio_{\text{act}} = \Delta bio \cdot \gamma_{\text{reg}} \qquad \text{5:3.2.1}$$

where $\Delta bio_{\text{act}}$ is actual daily biomass increase ($\text{kg/ha}$). Actual daily leaf area addition (Equations 5:2.1.16–5:2.1.17) is similarly scaled by the square root of $\gamma_{\text{reg}}$ during daily leaf growth:

$$\Delta LAI_{\text{act},i} = \Delta LAI_i\,\sqrt{\gamma_{\text{reg}}} \qquad \text{5:3.2.2}$$

where $\Delta LAI_{\text{act},i}$ is actual leaf area added on day $i$ and $\Delta LAI_i$ is unstressed potential leaf area addition on day $i$.

### Source Code Implementation

**Classification: Extended implementation (`pl_biomass_gro` takes `Min` over six satisfaction factors with optional multiplicative salinity `strss` and tracks plant carbon increment).**

Combining `strsw`, `strst`, `strsn`, `strsp`, `strsa`, and optional `strss` into `reg` (Equation 5:3.2.3, written as `Min` of satisfaction factors `1 - stress`), scaling `bioday * reg` into `pl_mass_up%m` (Equation 5:3.2.1), and computing net carbon gain (`0.42 * m`) execute in [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L128-L152):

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

Notice that `sqrt(reg)` scaling of potential leaf area growth (Equation 5:3.2.2) executes separately in `pl_leaf_gro` (owned in [Canopy Cover and Height](../../optimal-growth/potential-growth/canopy-cover-and-height.md)), and daily biomass increments are clamped `0. <= reg <= 1.` before updating HRU mass and carbon outputs.

Table: SWAT+ growth scaling variables in `pl_biomass_gro`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\gamma_{\text{reg}}$ ($0\text{--}1$) | `pcom(j)%plstr(ipl)%reg` | Minimum of `strsw`, `strst`, `strsn`, `strsp`, `strsa`, and `strss` (or `* strss` when `salt_effect == 1`) |
| $\Delta bio_{\text{act}}$ ($\text{kg/ha}$) | `pl_mass_up%m` | `bioday * reg`, adding `0.42 * m` to plant C |
| $\Delta LAI_{\text{act},i}$ | `deltalai` | Scaled by `Sqrt(reg)` in `pl_leaf_gro` |

### Related literature

Growth regulation and biomass/LAI stress scaling (Equations 5:3.2.1–5:3.2.3) follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ incorporates soil aeration stress (`strsa`) and optional salinity stress (`strss`, either inside `Min` or multiplied post-`Min`) into `reg` and tracks a `0.42` biomass-to-carbon gain for Century carbon (`cswat == 2`) and plant output totals.
