# Degradation

Dissolved and particulate pesticide in the water both break down by chemical and biological processes. SWAT+ applies first-order decay over the travel time through the channel, so the amount removed is:

$$pst_{\text{deg,wtr}} = pst_{\text{rchwtr}} \left(1 - e^{-k_{p,\text{aq}}\,TT}\right) \qquad \text{7:4.1.4}$$

where:

- $pst_{\text{deg,wtr}}$ is the pesticide removed from the water by degradation (mg).
- $pst_{\text{rchwtr}}$ is the pesticide in the water before degradation (mg).
- $k_{p,\text{aq}}$ is the decay rate constant in water (day⁻¹).
- $TT$ is the flow travel time in the channel (days).

The decay rate constant is related to the half-life of the pesticide in water:

$$k_{p,\text{aq}} = \frac{0.693}{t_{1/2,\text{aq}}} \qquad \text{7:4.1.5}$$

where:

- $k_{p,\text{aq}}$ is the decay rate constant in water (day⁻¹).
- $t_{1/2,\text{aq}}$ is the half-life in water (days).

The half-life can optionally be adjusted for water temperature, using the relationship described under [pesticide degradation](../../../section-3-nutrients-pesticides/pesticides/degradation.md).

Some of the degraded pesticide can become a daughter compound. The amount formed is:

$$pst_{\text{daughter}} = pst_{\text{deg,wtr}} \cdot fr_{\text{aq}} \cdot \frac{MW_{\text{daughter}}}{MW_{\text{parent}}} \qquad \text{7:4.1.6}$$

where:

- $pst_{\text{daughter}}$ is the daughter compound formed in the water (mg).
- $pst_{\text{deg,wtr}}$ is the parent pesticide degraded (mg).
- $fr_{\text{aq}}$ is the fraction of degraded parent that becomes this daughter in water.
- $MW_{\text{daughter}}$ is the molecular weight of the daughter (g/mol).
- $MW_{\text{parent}}$ is the molecular weight of the parent (g/mol).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Degradation in water | 7:4.1.4 | Exponential decay over travel time; replaces SWAT 2009 equation 7:4.1.6. |
| Decay rate constant | 7:4.1.5 | Direct. |
| Daughter formation | 7:4.1.6 | Added in SWAT+. |

[ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L121-L141) applies the decay and forms the daughter compounds:

[ch_rtpest.f90#L121-L141](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L121-L141)

```fortran
          pest_init = chpstmass
          if (pest_init > 1.e-12) then
            if (bsn_prm%temp_decay == 1) then
              decay_t = decay_temp_adjust(pestdb(jpst)%aq_hlife, temp_wat)
              pest_end = chpstmass * (decay_t ** tday)
            else
              pest_end = chpstmass * (pestcp(jpst)%decay_a ** tday)
            end if
            chpstmass = pest_end
            chpst%pest(ipest)%react = pest_init - pest_end
            !! add decay to daughter pesticides
            do imeta = 1, pestcp(jpst)%num_metab
              ipseq = pestcp(jpst)%daughter(imeta)%num
              ipdb = cs_db%pest_num(ipseq)
              mol_wt_rto = pestdb(ipdb)%mol_wt / pestdb(jpst)%mol_wt
              !! BUG FIX: local variable avoids double-counting with multiple parents
              metab_aq = chpst%pest(ipest)%react * pestcp(jpst)%daughter(imeta)%aq_fr * mol_wt_rto
              chpst_d(jrch)%pest(ipseq)%metab = chpst_d(jrch)%pest(ipseq)%metab + metab_aq
              hcs1%pest(ipseq) = hcs1%pest(ipseq) + metab_aq
            end do
          end if
```

The travel time is [at most one day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L116-L117).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{deg,wtr}}$ | `chpst%pest(ipest)%react` | Mass before decay minus mass after |
| $pst_{\text{rchwtr}}$ | `chpstmass` | Incoming plus stored pesticide |
| $k_{p,\text{aq}}$, $t_{1/2,\text{aq}}$ | `pestcp(jpst)%decay_a`, `pestdb(jpst)%aq_hlife` | [aq_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md); `decay_a` is the fraction left after one day |
| $TT$ | `tday` | Travel time in days, at most 1 |
| $pst_{\text{daughter}}$ | `metab_aq` | Added to the daughter's incoming mass |
| $fr_{\text{aq}}$ | `pestcp(jpst)%daughter(imeta)%aq_fr` | [aq_fr](../../../../introduction-1/databases/pest_metabolite.pes/aq_fr.md) |
| $MW_{\text{daughter}}$, $MW_{\text{parent}}$ | `pestdb(ipdb)%mol_wt`, `pestdb(jpst)%mol_wt` | [mol_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) |

The temperature adjustment is turned on with [exp_sed](../../../../introduction-1/basin-1/parameters.bsn/exp_sed.md) in parameters.bsn.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Nonpositive half-life removes everything:** A half-life of zero or less removes all of the pesticide in the water ([`pest_parm_read.f90#L69-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73)) (from source reading).
* **Calibrated half-life is ignored:** The fixed survival factor is computed before calibration ([`pest_parm_read.f90#L69-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73)), so calibrating the half-life changes channel degradation only with the temperature adjustment on (from source reading).
* **Daughter mass depends on list order:** Daughter mass formed in the water is passed downstream only if the daughter is listed after its parent ([`ch_rtpest.f90#L137-L139`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L137-L139)) (from source reading).

</details>

### Changes from SWAT 2009

- Degradation is exponential over the travel time, instead of the linear form of SWAT 2009 equation 7:4.1.6.
- The half-life can be adjusted for water temperature.
- Degradation can form daughter compounds.
- The half-life is set for each pesticide in pesticide.pes instead of the channel rate constant CHPST_REA (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.1.2, equations 7:4.1.6–7:4.1.7, p. 495. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=523)
