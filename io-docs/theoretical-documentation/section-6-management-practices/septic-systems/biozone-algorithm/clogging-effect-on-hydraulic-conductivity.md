# Clogging Effect on Hydraulic Conductivity

Plaque and other accumulated solids occupy pores in the biozone and restrict flow into the surrounding soil. Field experiments found that wastewater loading and the type of infiltrative surface affected estimates of biozone conductivity. [Bumgarner and McCray (2007)](https://pubmed.ncbi.nlm.nih.gov/17449084/)

The SWAT 2009 approximation scales saturated soil conductivity by the fraction of drainable storage currently filled with water. It increases linearly between field capacity and saturation when saturated storage exceeds field capacity.

$$
K_{\text{bz}} =
K_{\text{sat}}
\frac{\theta-\theta_{\text{f}}}{\theta_{\text{s}}-\theta_{\text{f}}}
\qquad \text{(7)}
$$

where:

- $K_{\text{bz}}$ is biozone hydraulic conductivity (mm/h).
- $K_{\text{sat}}$ is saturated hydraulic conductivity of the soil (mm/h).
- $\theta$ is the current water storage in the biozone (mm).
- $\theta_{\text{f}}$ is the biozone field capacity (mm).
- $\theta_{\text{s}}$ is the saturated water storage of the biozone (mm).

For gravity drainage, the historical routing equation uses the time needed to drain the storage between saturation and field capacity at the calculated biozone conductivity.

$$
T_{\text{perc}} = \frac{\theta_{\text{s}}-\theta_{\text{f}}}{K_{\text{bz}}}
$$

where $T_{\text{perc}}$ is the percolation travel time (h), $\theta_{\text{s}}$ and $\theta_{\text{f}}$ are saturated storage and field capacity (mm), and $K_{\text{bz}}$ is the biozone conductivity (mm/h).

### Source Code Implementation

Water routing calculates `sol_k_sep` in the active biozone layer when gravity-drainable water exceeds $10^{-5}$ mm and the layer is above freezing. The raw ratio uses `st`, `fc`, and `ul`. The routine first floors conductivity at $10^{-6}$ mm/h and then caps it at the soil's saturated conductivity. The upper cap can take precedence if that soil conductivity is below the floor. These bounds follow the division, so they provide no zero-denominator guard for an active layer with `ul = fc`. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L103-L114) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L51-L58) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L89)

The following excerpt comes from [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L102).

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
      !!  septic changes 1/28/09
      
      soil(j)%phys(ly1)%hk = Max(2., soil(j)%phys(ly1)%hk)

      !! compute seepage to the next layer
      sepday = (soil(j)%phys(ly1)%st - soil(j)%phys(ly1)%fc) * (1. - Exp(-24. / soil(j)%phys(ly1)%hk))
      sepday = Max(0., sepday)
      
      !! limit maximum seepage from biozone layer below potential perc amount
      if(ly1 == i_sep(j).and.sep(isep)%opt ==1) then
        sepday = min(sepday,sol_k_sep *24.)
        bz_perc(j) = sepday
      end if
```

**Suspected travel-time bug in 43ce5456.** The initial `hk` is a travel time in hours. The active biozone branch subtracts field capacity in mm from that travel time, then divides by `sol_k_sep`. The quantities in the subtraction have incompatible units. A two-hour floor applies to the resulting `hk` before the exponential routing step. The active biozone also caps the calculated seepage at conductivity multiplied by 24 hours, before the later flow adjustments. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L102) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L104-L117)

The later biozone call sets the system to failing when saturated storage falls to or below field capacity. This is a storage test. The conductivity floor is independent of it. On subsequent failing routing passes, the routine assigns a travel time of $10^{10}$ h and still evaluates the common seepage expression. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L102)

**Suspected recovery bug in 43ce5456.** The failure counter starts at zero and the increment requires an already positive value. A pinned-source search found no assignment that seeds it on entry to failure. A positive configured failure duration therefore cannot be reached through this counter. A zero duration satisfies the recovery comparison on entry to the failing branch. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L50) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L160) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204)

| Input | How SWAT+ uses it |
| --- | --- |
| [Saturated soil conductivity](../../../../introduction-1/soils/soils.sol/soil_k.md), [hydrologic soil group](../../../../introduction-1/soils/soils.sol/hyd_grp.md) | Supply the reference conductivity and select the fallback for nonpositive values. [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L60-L74) |
| [Biozone depth](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [biozone thickness](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md) | Help locate the layer where the conductivity adjustment applies. Thickness also scales its saturated storage. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L348) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199) |
| [Field-capacity coefficient](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [field-capacity exponent](../../../../introduction-1/structural-practices/septic.str/fc_exp.md), [biomass density](../../../../introduction-1/structural-practices/septic.str/bm_dens.md) | Affect the dynamic water-storage limits used in the conductivity ratio. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L199) |
| [Operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [failure duration](../../../../introduction-1/structural-practices/septic.str/t_fail.md) | Set the initial operation and the recovery comparison. The model can change operation after the storage test. [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L24-L29) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) |

#### Equation-to-code status

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Biozone conductivity, Eq. (7) | Direct | Evaluates the historical ratio using water storage and both limits as stored in the layer. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L78-L81) |
| Conductivity floor and cap | Code-only safeguard | Applies the lower limit followed by the saturated soil conductivity cap. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L82-L83) |
| Percolation travel time in Eq. (11) | Modified | Uses the previously calculated travel time in place of saturated storage in the numerator, a suspected bug. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L85) |
| Minimum routing time | Code-only safeguard | Floors the computed travel time at two hours before routing seepage. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L92-L95) |
| Conductivity limit on seepage, Eqs. (10) and (12) | Direct | Takes the smaller of the routed seepage and conductivity times 24 hours at this stage of routing. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L94-L102) |
| Failure threshold, section 6:4.2.1 | Direct | Sets failing operation when saturated storage reaches or falls below field capacity. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) |
| Failing-system routing time | Code-only safeguard | Sets `hk` to $10^{10}$ h in the failing branch. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L95) |
| Timed reactivation, section 6:4.2.1 | Modified | Contains a recovery branch, but the unseeded counter prevents it from reaching a positive duration. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L160) |

### Changes from SWAT 2009

SWAT+ retains the conductivity ratio and caps active seepage using the resulting conductivity. The pinned source adds conductivity bounds and substitutes a large routing time during failure. Its active travel-time expression differs from the historical equation, and its failure counter cannot reach a positive recovery duration from zero. [TR-406, pp. 398–399](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425), [p. 404](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=431)

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), SWAT 2009 Eqs. (7), (10)–(12), and section 6:4.2.1, is listed in the [theory references](../../../references.md). [TR-406, pp. 398–399](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425), [p. 404](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=431)
- **Tier A (Primary checked).** Siegrist et al. (2005), Eq. 4-9, gives the conductivity ratio in volumetric form and is listed in the [theory references](../../../references.md). [Project WU-HT-00-27, p. 4-6](https://decentralizedwater.waterrf.org/documents/WU-HT-00-27/WUHT0027_Composite.pdf#page=88)
- **Tier C (Inherited).** TR-406 attributes the conductivity relationship to Weintraub et al. (2002). It also cites Bumgarner and McCray (2007) for field evidence on loading and infiltrative surface effects. Both are listed in the [theory references](../../../references.md). [TR-406, p. 398](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425), [p. 407](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=434)
- **Tier C (Inherited).** The USEPA (1980) citation is background on clogging. The onsite wastewater design manual is missing from the [theory references](../../../references.md), where the USEPA (1980) entry is a lake-restoration report. [EPA 625/1-80-012](https://www.epa.gov/septic/onsite-wastewater-treatment-and-disposal-systems)
- **Tier E (Code-only safeguard).** The conductivity bounds and routing-time limits come from the pinned source. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L82-L92)
