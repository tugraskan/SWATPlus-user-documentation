# Biological Mixing

Soil organisms such as earthworms move organic material into mineral soil and redistribute constituents within it. This mixing can become more important when soil is tilled infrequently. In the daily formulation, mixing is restricted by the configured depth, the soil profile and the first frozen layer reached from the surface. Soil moisture affects recovery after mechanical disturbance, and soil temperature scales the amount mixed on each day.

The initial depth limit is the lesser of the configured depth and the profile depth.

$$
D_0 = \min(D_{\text{set}},D_{\text{soil}})
$$

where $D_0$ is the initial depth limit (mm), $D_{\text{set}}$ is the configured biological mixing depth (mm), and $D_{\text{soil}}$ is the depth of the soil profile (mm).

Let the effective mixing depth be the part of this interval above the first frozen layer. When that depth is positive, the temperature-adjusted layer efficiencies are weighted by the thickness of soil reached.

$$
\overline{E} = \frac{1}{D}\sum_i h_i E_i F(T_i)
$$

where:

- $\overline{E}$ is the dimensionless efficiency used for the mixed interval.
- $D$ is the effective mixing depth (mm).
- $i$ indexes the contributing layers.
- $h_i$ is the thickness of layer $i$ within the effective mixing depth (mm).
- $E_i$ is the dimensionless layer efficiency after accounting for recent disturbance.
- $F(T_i)$ is the dimensionless biological temperature response at soil temperature $T_i$ (°C).

The resulting efficiency serves the same role as implement efficiency in the [tillage redistribution equations](README.md). Each participating layer retains an unmixed share and receives part of the pooled material according to its share of the effective depth.

### Source Code Implementation

#### Inputs used in biological mixing

| Input | How SWAT+ uses it |
| --- | --- |
| [carbon](../../../../introduction-1/basin-1/codes.bsn/carbon.md) | Mode 2 invokes daily biological mixing. Mode 0 can invoke a separate year-end routine. |
| [Implement name](../../../../introduction-1/databases/tillage.til/name_tilldb.md), [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md), [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) | The biomix row supplies the daily base efficiency and maximum depth. If an available file has no biomix row, the reader uses 0.2 and 50 mm. |
| [bio_mix](../../../../introduction-1/hydrology/hydrology.hyd/bio_mix.md) | HRU efficiency for the year-end mode 0 calculation, with an initial depth capped at 50 mm. |
| [bio_consf](../../../../introduction-1/carbon/carbon.bsn/bio_consf.md), [till_eff_days](../../../../introduction-1/carbon/carbon.bsn/till_eff_days.md) | Set layer recovery after tillage and the duration of the tillage state. |
| [tmpf](../../../../introduction-1/carbon/carbon.bsn/tmpf.md), [tn](../../../../introduction-1/carbon/carbon.bsn/tn.md), [top](../../../../introduction-1/carbon/carbon.bsn/top.md), [tx](../../../../introduction-1/carbon/carbon.bsn/tx.md) | Select the temperature response and supply its minimum, optimum and maximum temperatures when the cardinal-temperature function is used. |
| [bmix_a](../../../../introduction-1/carbon/carbon.bsn/bmix_a.md), [bmix_b](../../../../introduction-1/carbon/carbon.bsn/bmix_b.md), [bmix_c](../../../../introduction-1/carbon/carbon.bsn/bmix_c.md) | Shape the clay-dependent biological disturbance factor used by the carbon routine. |

#### Daily and annual mixing

[till_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L46-L61) sets the daily mixing parameters. A missing tillage file takes the alternate branch without assigning the row fallback. [till_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L20-L27) and [tillage_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/tillage_data_module.f90#L7-L8)

In carbon mode 2, [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L403) calls the daily mixer only when the global efficiency exceeds $10^{-6}$, before surface and incorporated residue processing. [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L45-L46) declares the efficiency argument, but the routine uses the global parameter to gate the calculation and the initialized layer efficiencies to compute daily mixing. [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L114-L126) and [soil_nutcarb_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L251-L259)

```fortran
      if (bmix_eff > 1.e-6) then
        kk = soil(jj)%nly
        dtil = Min(soil(jj)%phys(kk)%d, bmix_depth) ! bmix_depth as read from tillage.till
```

A partially reached layer starts with the base efficiency scaled by its intersected thickness divided by full thickness. [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L128-L152) sets efficiency to zero on the tillage day. During recovery it adds a fraction of initial efficiency each day, capped at the initial value. The fraction is the consolidation coefficient at or above field capacity and is multiplied by the ratio of soil water to field capacity below it. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L146-L159) advances and eventually clears the tillage state.

[mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L198) accepts consecutive layers warmer than $10^{-6}$ °C and stops at the first colder layer before the depth limit. When the surface layer is excluded by temperature, the effective depth becomes zero and mixing is skipped. Temperature option 3 uses the exponential response in the daily routine. The other paths call [fcgd.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fcgd.f90#L14-L27), which returns zero at or outside the configured cardinal limits. In a layer cut by the mixing depth, the partial-layer branch omits the assignment of the current layer temperature. It uses the last full layer's temperature if one was processed. This is a suspected bug in 43ce5456. Scaling the partial layer's initial efficiency and weighting again by its intersected thickness are both present in the code.

The daily mixer redistributes mineral N and P, organic C, N and P pools, residue, texture fractions and soil water. The residue terms share the carbon-specific mechanical mixer's mismatched withdrawal and allocation weights and sequential depletion of surface residue. They can make the residue mass balance non-conservative, a suspected bug in 43ce5456. Bulk-density and pesticide writebacks are commented out, and the routine has no active salt, bacterial or pathogen mixing. [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L228-L259) and [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L262-L307)

In carbon mode 0, [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L339-L342) invokes the standard soil mixer at year-end if the HRU efficiency exceeds $10^{-6}$. Its depth starts at the smaller of 50 mm and the profile depth, with the shallow-depth substitution below. The annual branch has no freeze-depth or temperature-efficiency calculation. It shares the standard tillage routine's residue mass-balance issue and inactive pesticide writeback. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L100-L150), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L160-L175), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L189-L208) and [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L228-L236)

#### Equation-to-code status

| Equation or behavior | Status | Pinned implementation |
| --- | --- | --- |
| Initial depth $D_0$ | Direct | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L114-L116) limits daily mixing to the lesser of the configured and profile depths. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L100-L104) applies the analogous annual cap with 50 mm. |
| Effective daily depth $D$ | Direct | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L194) stops at the first frozen layer reached and skips mixing at zero effective depth. |
| Mean daily efficiency $\overline{E}$ | Modified | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L198) calculates the depth-weighted mean, with the partial-layer temperature issue above. |
| Layer recovery after tillage | Direct | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L128-L152) uses moisture-scaled recovery and limits efficiency to its initial value. |
| Layer redistribution and surface incorporation | Modified | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L208-L250) and [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L252-L300) apply depth weighting to the active pools, with the residue exceptions above. |
| Biological disturbance factor | Direct | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L300-L308) updates the factor through [mgt_tillfactor.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_tillfactor.f90#L57-L89). The biological term is calculated without accumulating the previous day's biological disturbance. [cbn_zhang2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L395-L398) consumes the combined tillage factor in decomposition option 3. |
| Pesticide, salt, bacteria and bulk-density redistribution | Not implemented | [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L118-L121) contains an empty pathogen block. [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L294-L307) updates texture and water but leaves bulk density and pesticides untouched. Neither biological mixing path adds a salt or bacteria transfer. |
| Enable threshold and minimum depth | Code-only safeguard | [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L397) and [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L114-L126) gate the calculation and substitute 11 mm for an initial eligible depth below 10 mm. The annual routine has the same shallow-depth substitution after its positive-depth check. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L123-L132) |

### Changes from SWAT 2009

SWAT 2009 describes user-controlled biological mixing down to 300 mm or the profile bottom, using the same nutrient redistribution method as tillage. SWAT+ uses a 50 mm initial cap for annual mixing in carbon mode 0. Carbon mode 2 instead uses a configurable depth and daily temperature and disturbance adjustments.

### Related literature

- **Tier A (Primary checked)** — Neitsch et al. (2011), SWAT 2009 theoretical documentation, §6:1.6, p. 361. The biological mixing subsection gives the original depth and references the tillage calculation without a separate numbered equation. It is listed in [References](../../../references.md). [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=388)
- **Tier E (Code-only safeguard)** — The numerical thresholds and shallow-depth substitution are documented from the pinned source. [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L114-L126) and [mgt_biomix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L198)
