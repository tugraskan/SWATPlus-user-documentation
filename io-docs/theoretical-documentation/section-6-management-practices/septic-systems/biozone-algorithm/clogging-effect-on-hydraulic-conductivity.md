# Clogging Effect on Hydraulic Conductivity

Accumulated plaque and effluent solids occupy biozone pore space and reduce hydraulic conductivity over time (USEPA, 1980). Field-scale experiments indicate that biozone hydraulic conductivity depends primarily on wastewater loading rate and the type of infiltrative surface (Bumgarner and McCray, 2007).

Following Weintraub et al. (2002), biozone hydraulic conductivity scales saturated soil hydraulic conductivity linearly by the fraction of drainable pore space filled with water:

$$
K_{\text{bz}} =
K_{\text{sat}}
\frac{\theta - \theta_{\text{f}}}{\theta_{\text{s}} - \theta_{\text{f}}}
\qquad \text{(7)}
$$

where:

* $K_{\text{bz}}$ is the effective biozone hydraulic conductivity (mm/h),
* $K_{\text{sat}}$ is the saturated hydraulic conductivity of the soil layer (mm/h),
* $\theta$ is the current biozone water storage (mm),
* $\theta_{\text{f}}$ is the biozone field capacity (mm), and
* $\theta_{\text{s}}$ is the biozone saturated water storage (mm).

The resulting conductivity governs percolation travel time and downward drainage out of the biozone (see [Soil Moisture and Percolation](soil-moisture-and-percolation.md)).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Biozone hydraulic conductivity $K_{\text{bz}}$ | (7) | Direct in [`swr_percmicro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L78-L81); no zero-denominator guard before dividing by `ul - fc`. |
| Conductivity bounds | Code-only safeguard | [`swr_percmicro.f90#L82-L83`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L82-L83) floors `sol_k_sep` at `1.e-6` mm/h and then caps it at `soil(j)%phys(ly1)%k` (cap takes precedence if `k < 1.e-6`). |
| Active percolation travel time | Modified | [`swr_percmicro.f90#L75`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75) and [`#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L84) subtract `fc` (mm) from `hk` (h) before dividing by `sol_k_sep` (suspected bug). |
| Failing-system travel time and minimum | Code-only safeguard | Sets `hk = 1.e10` h when `opt == 2` ([`swr_percmicro.f90#L86-L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L88)) and floors all `hk` at `2.` h (`#L92`). |

#### Active and failing routing branches

When gravity-drainable water exceeds `1.e-5` mm ([`swr_percmain.f90#L111-L114`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L111-L114)) and layer temperature exceeds `0 °C` ([`swr_percmicro.f90#L55-L58`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L55-L58)), [`swr_percmicro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L89) evaluates biozone conductivity and travel time:

[`swr_percmicro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L89)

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

After flooring `hk` at `2.` h (`#L92`), active percolation is capped at `sol_k_sep * 24.` ([`swr_percmicro.f90#L95-L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L95-L102)) before mass-balance adjustments (`#L109-L117`). Two suspected defects recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md) affect this behavior: line 84 subtracts `fc` (mm) from `hk` (h) rather than `ul` (mm), and the failure transition ([`sep_biozone.f90#L201-L204`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204)) leaves `sep_tsincefail` at `0` so positive repair intervals (`t_fail`) never expire.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Saturated soil hydraulic conductivity $K_{\text{sat}}$ | `soil(j)%phys(ly1)%k` | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md), [hyd_grp](../../../../introduction-1/soils/soils.sol/hyd_grp.md) fallback in [`soil_phys_init.f90#L62-L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L62-L74)) |
| Biozone depth and thickness | `z`, `thk` | Input ([dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md)) |
| Dynamic storage parameters | `fc1`, `fc2`, `bd` | Input ([fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md), [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md)) |
| Operation flag and repair delay | `opt`, `t_fail` | Input ([operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md), [`septic_data_module.f90#L23-L30`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L23-L30)) |

### Changes from SWAT 2009

* SWAT+ retains Eq. (7) for active biozone conductivity and adds conductivity bounds (`1.e-6` mm/h floor, soil `k` cap), a 2 h minimum travel time, and a $10^{10}$ h travel time during hydraulic failure.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.4, Eq. (7), p. 398, and Section 6:4.2.1, p. 404. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, p. 398](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425) · [p. 404](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=431).
* Siegrist et al. (2005), Project No. WU-HT-00-27, Eq. 4-9, p. 4-6 (included in the [theory references](../../../references.md)).
* Weintraub et al. (2002) and Bumgarner and McCray (2007) provide the conductivity formulation and field evidence (included in the [theory references](../../../references.md)).
* U.S. Environmental Protection Agency (1980), EPA 625/1-80-012, provides background on soil clogging ([Onsite Manual](https://www.epa.gov/septic/onsite-wastewater-treatment-and-disposal-systems); [theory references](../../../references.md)).
