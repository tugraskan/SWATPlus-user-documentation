# Degradation

Dissolved and particulate pesticide in the active sediment layer both break down by chemical and biological processes. SWAT+ applies first-order decay over one day, so the amount removed is:

$$pst_{\text{deg,sed}} = pst_{\text{rchsed}} \left(1 - e^{-k_{p,\text{sed}}}\right) \qquad \text{7:4.2.3}$$

where:

- $pst_{\text{deg,sed}}$ is the pesticide removed from the sediment by degradation (mg).
- $pst_{\text{rchsed}}$ is the pesticide in the sediment before degradation (mg).
- $k_{p,\text{sed}}$ is the decay rate constant in the sediment (day⁻¹).

The decay rate constant is related to the half-life of the pesticide in the sediment:

$$k_{p,\text{sed}} = \frac{0.693}{t_{1/2,\text{sed}}} \qquad \text{7:4.2.4}$$

where:

- $k_{p,\text{sed}}$ is the decay rate constant in the sediment (day⁻¹).
- $t_{1/2,\text{sed}}$ is the half-life in the sediment (days).

The half-life can optionally be adjusted for water temperature, using the relationship described under [pesticide degradation](../../../section-3-nutrients-pesticides/pesticides/degradation.md).

Some of the degraded pesticide can become a daughter compound. The amount formed is:

$$pst_{\text{daughter}} = pst_{\text{deg,sed}} \cdot fr_{\text{ben}} \cdot \frac{MW_{\text{daughter}}}{MW_{\text{parent}}} \qquad \text{7:4.2.5}$$

where:

- $pst_{\text{daughter}}$ is the daughter compound formed in the sediment (mg).
- $pst_{\text{deg,sed}}$ is the parent pesticide degraded (mg).
- $fr_{\text{ben}}$ is the fraction of degraded parent that becomes this daughter in the sediment.
- $MW_{\text{daughter}}$ is the molecular weight of the daughter (g/mol).
- $MW_{\text{parent}}$ is the molecular weight of the parent (g/mol).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Degradation in the sediment | 7:4.2.3 | Exponential decay over one day; replaces SWAT 2009 equation 7:4.2.8. |
| Decay rate constant | 7:4.2.4 | Direct. |
| Daughter formation | 7:4.2.5 | Added in SWAT+. |

[ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L216-L236) applies the decay and forms the daughter compounds:

[ch_rtpest.f90#L216-L236](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L216-L236)

```fortran
        pest_init = sedpstmass
        if (pest_init > 1.e-12) then
          if (bsn_prm%temp_decay == 1) then
            decay_t = decay_temp_adjust(pestdb(jpst)%ben_hlife, temp_wat)
            pest_end = sedpstmass * decay_t
          else
            pest_end = sedpstmass * pestcp(jpst)%decay_b
          end if
          sedpstmass = pest_end
          chpst%pest(ipest)%react_bot = pest_init - pest_end
          !! add decay to daughter pesticides
          do imeta = 1, pestcp(jpst)%num_metab
            ipseq = pestcp(jpst)%daughter(imeta)%num
            ipdb = cs_db%pest_num(ipseq)
            mol_wt_rto = pestdb(ipdb)%mol_wt / pestdb(jpst)%mol_wt
            !! BUG FIX: local variable avoids double-counting with multiple parents
            metab_ben = chpst%pest(ipest)%react_bot * pestcp(jpst)%daughter(imeta)%ben_fr * mol_wt_rto
            chpst_d(jrch)%pest(ipseq)%metab_bot = chpst_d(jrch)%pest(ipseq)%metab_bot + metab_ben
            ch_benthic(jrch)%pest(ipseq) = ch_benthic(jrch)%pest(ipseq) + metab_ben
          end do
        end if
```

Decay here covers a full day, whatever the travel time, but only on [days with channel inflow](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L193).

A daughter listed after its parent can start to degrade on the day it forms; one listed before its parent starts on a later day.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{deg,sed}}$ | `chpst%pest(ipest)%react_bot` | Mass before decay minus mass after |
| $pst_{\text{rchsed}}$ | `sedpstmass` | Sediment pesticide after the other exchanges with the water |
| $k_{p,\text{sed}}$, $t_{1/2,\text{sed}}$ | `pestcp(jpst)%decay_b`, `pestdb(jpst)%ben_hlife` | [ben_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md); `decay_b` is the fraction left after one day |
| $pst_{\text{daughter}}$ | `metab_ben` | Added to the daughter's sediment store |
| $fr_{\text{ben}}$ | `pestcp(jpst)%daughter(imeta)%ben_fr` | [ben_fr](../../../../introduction-1/databases/pest_metabolite.pes/ben_fr.md) |
| $MW_{\text{daughter}}$, $MW_{\text{parent}}$ | `pestdb(ipdb)%mol_wt`, `pestdb(jpst)%mol_wt` | [mol_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) |

The temperature adjustment is turned on with [exp_sed](../../../../introduction-1/basin-1/parameters.bsn/exp_sed.md) in parameters.bsn.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Nonpositive half-life removes everything:** A half-life of zero or less removes all of the pesticide in the sediment ([`pest_parm_read.f90#L74-L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L74-L78)) (from source reading).
* **Calibrated half-life is ignored:** The fixed survival factor is computed before calibration ([`pest_parm_read.f90#L74-L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L74-L78)), so calibrating the sediment half-life changes channel degradation only with the temperature adjustment on (from source reading).

</details>

### Changes from SWAT 2009

- Degradation is exponential over one day, instead of the linear form of SWAT 2009 equation 7:4.2.8.
- The half-life can be adjusted for water temperature.
- Degradation can form daughter compounds.
- The half-life is set for each pesticide in pesticide.pes instead of the channel rate constant SEDPST_REA (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.2.2, equations 7:4.2.8–7:4.2.9, pp. 499–500. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=527)
