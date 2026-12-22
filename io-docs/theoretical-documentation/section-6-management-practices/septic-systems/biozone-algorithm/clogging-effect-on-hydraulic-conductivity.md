# Clogging Effect on Hydraulic Conductivity

Plaque and other accumulated solids occupy pores in the biozone and restrict flow into the surrounding soil. Field experiments found that wastewater loading and the type of infiltrative surface affected estimates of biozone conductivity. [Bumgarner and McCray (2007)](https://pubmed.ncbi.nlm.nih.gov/17449084/)

The model scales saturated soil conductivity by the fraction of drainable storage currently filled with water. It increases linearly between field capacity and saturation when saturated storage exceeds field capacity.

$$
K_{\text{bz}} =
K_{\text{sat}}
\frac{\theta-\theta_{\text{f}}}{\theta_{\text{s}}-\theta_{\text{f}}} \qquad \text{6:4.1.7}
$$

where:

- $K_{\text{bz}}$ is biozone hydraulic conductivity (mm/h).
- $K_{\text{sat}}$ is saturated hydraulic conductivity of the soil (mm/h).
- $\theta$ is the current water storage in the biozone (mm).
- $\theta_{\text{f}}$ is the biozone field capacity (mm).
- $\theta_{\text{s}}$ is the saturated water storage of the biozone (mm).

The conductivity stays between a very small positive value and the saturated conductivity of the soil. It sets the upper limit on drainage from the biozone, as described in [Soil Moisture and Percolation](soil-moisture-and-percolation.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.7 Biozone conductivity | $K_{\text{bz}} = K_{\text{sat}} \frac{\theta-\theta_{\text{f}}}{\theta_{\text{s}}-\theta_{\text{f}}}$ | **Direct**. Evaluates the historical ratio using water storage and both limits as stored in the layer. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L78-L81) |
| Conductivity floor and cap | Not an equation | **Code-only safeguard**. Applies the lower limit followed by the saturated soil conductivity cap. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L82-L83) |
| Percolation travel time | Not an equation | **Modified**. Uses the previously calculated travel time in place of saturated storage in the numerator, a suspected bug. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L85) |
| Minimum routing time | Not an equation | **Code-only safeguard**. Floors the computed travel time at two hours before routing seepage. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L92-L95) |
| Conductivity limit on seepage | Not an equation | **Direct**. Takes the smaller of the routed seepage and conductivity times 24 hours at this stage of routing. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L94-L102) |
| Failure threshold | Not an equation | **Direct**. Sets failing operation when saturated storage reaches or falls below field capacity. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) |
| Failing-system routing time | Not an equation | **Code-only safeguard**. Sets `hk` to $10^{10}$ h in the failing branch. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L95) |
| Timed reactivation | Not an equation | **Modified**. Contains a recovery branch, but the unseeded counter prevents it from reaching a positive duration. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L160) |

Water routing calculates `sol_k_sep` in the active biozone layer when gravity-drainable water exceeds $10^{-5}$ mm and the layer is above freezing. The raw ratio uses `st`, `fc`, and `ul`. The routine first floors conductivity at $10^{-6}$ mm/h and then caps it at the soil's saturated conductivity. The upper cap can take precedence if that soil conductivity is below the floor. These bounds follow the division, so they provide no zero-denominator guard for an active layer with `ul = fc`. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L103-L114) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L51-L58) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L89)

The following excerpt comes from [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L89) (for the subsequent 2 h travel-time floor, storage-routing equation, and conductivity cap at lines 92–102, see [Soil Moisture and Percolation](soil-moisture-and-percolation.md)).

```fortran
      soil(j)%phys(ly1)%hk = (soil(j)%phys(ly1)%ul - soil(j)%phys(ly1)%fc) / soil(j)%phys(ly1)%k

      !! septic changes 1/28/09
      if (ly1 == i_sep(j)) then
         if (sep(isep)%opt  == 1) then !active system
           sol_k_sep = soil(j)%phys(ly1)%k * (soil(j)%phys(ly1)%st - soil(j)%phys(ly1)%fc) /     &
                                              (soil(j)%phys(ly1)%ul - soil(j)%phys(ly1)%fc)
           sol_k_sep = Max(1.e-6, sol_k_sep)
           sol_k_sep = Min(soil(j)%phys(ly1)%k, sol_k_sep)
           soil(j)%phys(ly1)%hk = (soil(j)%phys(ly1)%hk - soil(j)%phys(ly1)%fc) / sol_k_sep

         elseif (sep(isep)%opt  == 2) then !failing system
           soil(j)%phys(ly1)%hk = 1.e10
         endif
      endif
```

**Suspected travel-time bug.** The initial `hk` is a travel time in hours. The active biozone branch subtracts field capacity in mm from that travel time, then divides by `sol_k_sep`. The quantities in the subtraction have incompatible units. A two-hour floor applies to the resulting `hk` before the exponential routing step. The active biozone also caps the calculated seepage at conductivity multiplied by 24 hours, before the later flow adjustments. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L102) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L104-L117)

The later biozone call sets the system to failing when saturated storage falls to or below field capacity. This is a storage test. The conductivity floor is independent of it. On subsequent failing routing passes, the routine assigns a travel time of $10^{10}$ h and still evaluates the common seepage expression. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L102)

**Suspected recovery bug.** The failure counter starts at zero and the increment requires an already positive value. A source search found no assignment that seeds it on entry to failure. A positive configured failure duration therefore cannot be reached through this counter. A zero duration satisfies the recovery comparison on entry to the failing branch. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L50) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L160) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204)

Inputs and state used on this page:

- Soil saturated hydraulic conductivity and group: `soil(j)%phys(ly)%k`, `hyd_grp` fallback. Input: [soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md), [hyd_grp](../../../../introduction-1/soils/soils.sol/hyd_grp.md) via [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L60-L74)
- Biozone placement depth and thickness: `dp_bioz`, `thk_bioz`. Input: [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md) via [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L348), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199)
- Dynamic storage parameters: `fc_lin`, `fc_exp`, `bm_dens`. Input: [fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md), [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md) via [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L199)
- Operation flag and repair delay: `opt`, `t_fail` (days). Input: [operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md) via [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L24-L29), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{\text{bz}}$ (mm/h) | `sol_k_sep` | Bounded after the division |
| $K_{\text{sat}}$ (mm/h) | `soil(j)%phys(ly1)%k` | [soil\_k](../../../../introduction-1/soils/soils.sol/soil_k.md) in `soils.sol` |
| $\theta$, $\theta_{\text{f}}$, $\theta_{\text{s}}$ (mm) | `soil(j)%phys(ly1)%st`, `%fc`, `%ul` | Stored relative to the wilting point |

### Changes from SWAT 2009

SWAT+ retains the conductivity ratio and caps active seepage using the resulting conductivity. The current code adds conductivity bounds and substitutes a large routing time during failure. Its active travel-time expression differs from the historical equation, and its failure counter cannot reach a positive recovery duration from zero.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.4 and §6:4.2.1, Eq. 7 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
- Weintraub, L. et al., 2002. Modifications of WARMF to Assess the Efficacy of Onsite Wastewater Systems on Public Health, WEFTEC, Chicago, IL.
- Bumgarner, J.R., McCray, J.E., 2007. Estimating Biozone Hydraulic Conductivity in Wastewater Soil-infiltration Systems using Inverse Numerical modeling. Water Research, 41(11): 2349-2360.
