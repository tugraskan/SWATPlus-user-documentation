# Degradation

Dissolved and particulate pesticide in the reach water degrade through chemical and biological processes. The loss follows first-order kinetics, so the remaining mass decreases exponentially with the time spent in the reach:

$$
pst_{\text{deg,wtr}} = pst_{\text{rchwtr}}\left[1 - \exp\left(-\frac{0.693}{t_{1/2,\text{aq}}}\,TT\right)\right] \qquad \text{7:4.1.4}
$$

where:

- $pst_{\text{deg,wtr}}$ is the pesticide mass removed from the water by degradation (mg).
- $pst_{\text{rchwtr}}$ is the pesticide mass in the water layer before degradation (mg).
- $t_{1/2,\text{aq}}$ is the half-life of the compound in water (days).
- $TT$ is the travel time through the reach (days).

The constant 0.693 is the natural logarithm of 2. An optional adjustment shortens the half-life in warm water and lengthens it in cold water.

Part of the degraded mass can form daughter compounds. The mass of each daughter depends on its formation fraction and on the ratio of molecular weights:

$$
pst_{\text{met,wtr}} = f_{\text{met,aq}}\,\frac{MW_{\text{d}}}{MW_{\text{p}}}\,pst_{\text{deg,wtr}} \qquad \text{7:4.1.5}
$$

where:

- $pst_{\text{met,wtr}}$ is the daughter mass formed in the water (mg).
- $f_{\text{met,aq}}$ is the formation fraction in water (dimensionless).
- $MW_{\text{d}}$ is the molecular weight of the daughter (g/mol).
- $MW_{\text{p}}$ is the molecular weight of the parent (g/mol).
- $pst_{\text{deg,wtr}}$ is the pesticide mass removed from the water by degradation (mg).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.1.4 Degradation in the water | $pst_{\text{deg,wtr}} = pst_{\text{rchwtr}}\left[1 - \exp\left(-\frac{0.693}{t_{1/2,\text{aq}}}\,TT\right)\right]$ | **Modified**. The daily survival factor is raised to the power of the travel time. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L120-L130) |
| 7:4.1.5 Daughter formation in the water | $pst_{\text{met,wtr}} = f_{\text{met,aq}}\,\frac{MW_{\text{d}}}{MW_{\text{p}}}\,pst_{\text{deg,wtr}}$ | **SWAT+ addition**. Added to the incoming mass of each daughter compound. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L131-L140) |
| Temperature adjustment of the half-life | Not an equation | **SWAT+ addition**. Optional. Uses the mixed water temperature. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L123-L125) [pest_tempdecay_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_tempdecay_module.f90#L32-L36) |

Water-column exponential decay (using either `decay_temp_adjust` when `bsn_prm%temp_decay == 1` or precomputed `pestcp(jpst)%decay_a ** tday`) and aqueous metabolite transfers execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L120-L141):

```fortran
          !! calculate amount of pesticide that undergoes chemical or biological degradation on day in reach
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

With the optional adjustment, [pest_tempdecay_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_tempdecay_module.f90#L32-L36) changes the half-life with a factor of 2.58 for each 10 °C of difference from 25 °C. The daily survival factor without the adjustment is calculated once in [pest_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73). A half-life of zero gives a factor of zero, so the whole mass degrades.

The code has no check for a parent molecular weight of zero or for a daughter that was not found in the pesticide list.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Half-life $t_{1/2,\text{aq}}$ (days) | `pestdb(jpst)%aq_hlife` | [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) in `pesticide.pes` |
| Water-layer mass $pst_{\text{rchwtr}}$ (mg) | `chpstmass` | Current value after the preceding processes |
| Degraded mass $pst_{\text{deg,wtr}}$ (mg) | `chpst%pest(ipest)%react` | Calculated |
| Daughter mass $pst_{\text{met,wtr}}$ (mg) | `metab_aq` | Calculated |
| Formation fraction $f_{\text{met,aq}}$ | `pestcp(jpst)%daughter(imeta)%aq_fr` | [aq\_fr](../../../../introduction-1/databases/pest_metabolite.pes/aq_fr.md) in `pest_metabolite.pes` |
| Molecular weights $MW_{\text{d}}$, $MW_{\text{p}}$ (g/mol) | `pestdb(ipdb)%mol_wt`, `pestdb(jpst)%mol_wt` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |

### Changes from SWAT 2009

SWAT 2009 multiplied the mass by a rate constant and the travel time (equation 7:4.1.6). SWAT+ uses exponential decay with the half-life of the compound. It adds an optional temperature adjustment and the formation of daughter compounds.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.1.2, Eq. 7:4.1.6–7:4.1.7 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
