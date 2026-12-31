# Simulating Active and Failing Systems

An active onsite wastewater system (typical service life 10–25 years) treats effluent within the biozone as water percolates into the subsoil. As suspended solids and microbial plaque fill pore space, saturated storage decreases while filamentous live biomass raises field capacity. Hydraulic failure—the sole failure mode modeled—occurs when drainable storage closes:

$$
S_{\text{sat}} \le S_{\text{fc}}
$$

where:

* $S_{\text{sat}}$ is the biozone water storage capacity at saturation (mm), and
* $S_{\text{fc}}$ is the biozone water storage capacity at field capacity (mm, on the same storage basis).

Once downward drainage is restricted, water backs up into overlying soil layers and can eventually pond at the surface or run off. In the conceptual cycle (Figure 6:4-3), failure days begin counting once effluent saturates overlying soil, upward-moving effluent transports untreated constituents with it, and after a user-specified repair period (typically 2–3 months) the system is reset to a fresh active state.

![Figure 6:4-3. Biozone algorithm flowchart showing active-system updates (moisture capacity, biomass, plaque, N, P, BOD, and fecal coliform), transition on hydraulic failure, failure-day counting, surface ponding via upper-layer saturation, and parameter reinitialization after repair.](<../../../../.gitbook/assets/new4 (1).jpg>)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Hydraulic failure threshold $S_{\text{sat}} \le S_{\text{fc}}$ | Unnumbered | Direct in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204); clamps `ul = fc` and sets `sep(isep)%opt = 2`. |
| Failing-system percolation restriction | Modified | [`swr_percmicro.f90#L86-L96`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L96) sets travel time `hk = 1.e10` h when `opt == 2`. |
| Upward overflow and failing-effluent transport | Not implemented | General saturation excess runs in [`swr_satexcess.f90#L42-L93`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L93); `sep_biozone` returns early on failure with zero `qsrf` and zero `qstemm`. |
| Failure-day counter and repair reset | Modified | [`sep_biozone.f90#L132-L160`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) increments `sep_tsincefail` only when `> 0`, stalling positive `tfail` durations (suspected defect). |

#### State scoping, failure transition, and repair logic

`sep(isep)%opt` encodes `0` (not operated), `1` (active), or `2` (failing), while `sep(isep)%typ` independently selects effluent chemistry ([`septic_data_module.f90#L23-L29`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L23-L29), [`sep_read.f90#L19-L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L19-L28), [`allocate_parms.f90#L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L66), [`structure_set_parms.f90#L115-L116`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116)). Daily calls require `opt /= 0`, `time%yrc >= yr`, and biozone soil temperature above `0 °C` ([`hru_control.f90#L414-L419`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)). After updating `fc` and `ul` (`#L191-L199`), [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204) tests failure and continues through the remaining active equations on that call:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204)

```fortran
    if(soil(j)%phys(bz_lyr)%ul.le.soil(j)%phys(bz_lyr)%fc) then
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%fc
      sep(isep)%opt  = 2
    endif
```

On subsequent eligible calls with `opt == 2`, [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L135-L140) checks the repair duration and, once reached, resets `opt = 1`, `ul`, `fc`, nutrient pools, `biom`, `plqm`, `bio_bod`, `fcoli`, and `sep_tsincefail` (`#L141-L157`) before returning:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L135-L140)

```fortran
      ! increment the number of failing days
      if(sep_tsincefail(j)>0) sep_tsincefail(j) = sep_tsincefail(j) + 1

      ! convert the failing system into an active system if duration of failing ends
      if (sep_tsincefail(j) >= sep(isep)%tfail) then
         sep(isep)%opt  = 1
```

Suspected defects recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md) affect this cycle: `sep(isep)%opt` is stored on the shared structural record (so one HRU failing changes state for all HRUs referencing that record without resetting their HRU-local pools); `sep_tsincefail` starts at `0` ([`allocate_parms.f90#L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50), [`zero1.f90#L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L51)) and is never seeded on entry to failure (so positive `tfail` values never expire, whereas `tfail <= 0` resets immediately); `qstemm` stays zero; and the active branch `hk` calculation has a unit mismatch ([`swr_percmicro.f90#L75-L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L88)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Operation state and start year | `sep(isep)%opt`, `sep(isep)%yr` | Input ([operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md)) |
| Effluent chemistry record index | `sep(isep)%typ` | Input ([typ](../../../../introduction-1/structural-practices/septic.str/typ.md)) |
| Repair duration threshold | `sep(isep)%tfail` (days) | Input ([t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md)) |
| Biozone capacity and biomass parameters | `thk`, `bm_dens`, `fc_lin`, `fc_exp` | Input ([thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md), [fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md)) |
| Soil saturated hydraulic conductivity | `soil(j)%phys(bz_lyr)%k` (mm/h) | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)) |

### Changes from SWAT 2009

* SWAT+ retains the hydraulic-failure threshold ($S_{\text{sat}} \le S_{\text{fc}}$) and the pool-reinitialization branch after the configured failure interval.
* SWAT+ clamps saturated storage to field capacity upon failure and sets a $10^{10}$ h travel time during failing-system percolation routing, while leaving general saturation excess to the HRU redistribution routine.

### Related literature

* Neitsch et al. (2011), Sections 6:4.1.8 and 6:4.2.1, and Figure 6:4-3, pp. 402–405, describes active/failing septic cycling in prose (no numbered equations). Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 403–405](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=430).
* Siegrist et al. (2005), Project No. WU-HT-00-27, provides the underlying biozone model (included in the [theory references](../../../references.md)).
