# Degradation

Pesticide in the active bed layer degrades through chemical and biological processes. The bed layer stays in the reach, so the loss is calculated for a full day and does not depend on the travel time of the water:

$$
pst_{\text{deg,sed}} = pst_{\text{rchsed}}\left[1 - \exp\left(-\frac{0.693}{t_{1/2,\text{sed}}}\right)\right] \qquad \text{7:4.2.3}
$$

where:

- $pst_{\text{deg,sed}}$ is the pesticide mass removed from the bed layer by degradation in one day (kg).
- $pst_{\text{rchsed}}$ is the pesticide mass in the bed layer before degradation (kg).
- $t_{1/2,\text{sed}}$ is the half-life of the compound in the bed sediment (days).

The optional temperature adjustment described for [degradation in the water](../pesticide-in-the-water/degradation.md) also applies here. Part of the degraded mass can form daughter compounds in the bed, in proportion to a formation fraction for bed sediment and the ratio of molecular weights.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.2.3 Degradation in the bed | $pst_{\text{deg,sed}} = pst_{\text{rchsed}}\left[1 - \exp\left(-\frac{0.693}{t_{1/2,\text{sed}}}\right)\right]$ | **Modified**. The daily survival factor is applied once per day. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L214-L225) |
| Daughter formation in the bed | Not an equation | **SWAT+ addition**. Added to the bed mass of each daughter compound. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L226-L235) |

Daily benthic degradation and parent-to-daughter metabolite accumulation in bed sediment execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L214-L236):

```fortran
        !! benthic processes
        !! calculate loss of pesticide from bed sediments by reaction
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

`decay_t` uses mixed water temperature `temp_wat` over a full 1-day step (not raised to `tday`), and the daughter loop assumes sequential order `ipseq > ipest` if daughters are to decay in the same daily call.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Half-life $t_{1/2,\text{sed}}$ (days) | `pestdb(jpst)%ben_hlife` | [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) in `pesticide.pes` |
| Bed-layer mass $pst_{\text{rchsed}}$ (kg) | `sedpstmass` | Current value after the preceding processes |
| Degraded mass $pst_{\text{deg,sed}}$ (kg) | `chpst%pest(ipest)%react_bot` | Calculated |

### Changes from SWAT 2009

SWAT 2009 multiplied the bed mass by a daily rate constant (equation 7:4.2.8). SWAT+ uses exponential decay with the half-life of the compound. It adds an optional temperature adjustment and the formation of daughter compounds.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.2.2, Eq. 7:4.2.8–7:4.2.9 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
