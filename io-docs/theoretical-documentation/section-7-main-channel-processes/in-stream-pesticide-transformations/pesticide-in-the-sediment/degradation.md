# Degradation

Dissolved and sediment-sorbed pesticide in the active benthic sediment layer undergo chemical and biological degradation. In the linearized SWAT 2009 formulation, daily benthic degradation loss is proportional to the first-order sediment decay constant $k_{p,\text{sed}}$ ($1/\text{day}$) and current bed pesticide mass $pst_{\text{rchsed}}$ ($\text{mg pst}$):

$$pst_{\text{deg,sed}} = k_{p,\text{sed}}\,pst_{\text{rchsed}} \qquad \text{7:4.2.8}$$

where $k_{p,\text{sed}}$ is derived from the benthic sediment half-life $t_{1/2,\text{sed}}$ ($\text{days}$):

$$k_{p,\text{sed}} = \frac{0.693}{t_{1/2,\text{sed}}} \qquad \text{7:4.2.9}$$

In SWAT+, benthic decay runs daily (even when flow travel time is short or flow is below the in-stream process cutoff, without a travel-time multiplier), applying exact exponential decay via the precomputed benthic survival factor $\exp(-\ln(2)/t_{1/2,\text{sed}})$ or a temperature-adjusted survival factor when temperature decay is active, and adds benthic metabolite mass to daughter bed sediment pools.

### Source Code Implementation

**Classification: Extended implementation (`ch_rtpest` applies exponential `decay_b` or `decay_temp_adjust(ben_hlife, temp_wat)` daily and accumulates benthic daughter metabolites).**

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

Note that `decay_t` here uses mixed water temperature `temp_wat` over a full 1-day step (not raised to `tday`), and the daughter loop assumes sequential order `ipseq > ipest` if daughters are to decay in the same daily call.

Table: SWAT+ benthic pesticide degradation inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $t_{1/2,\text{sed}}$ ($\text{days}$) | `pestdb(jpst)%ben_hlife` | Benthic half-life in [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) (`pesticide.pes`) |
| Daily survival factor | `pestcp(jpst)%decay_b`, `decay_t` | $\exp(-0.693/t_{1/2,\text{sed}})$ or `decay_temp_adjust` |
| Benthic metabolite fraction | `pestcp(jpst)%daughter(imeta)%ben_fr` | Parent-to-daughter fraction in [ben\_fr](../../../../introduction-1/databases/pest_metabolite.pes/ben_fr.md) (`pest_metabolite.pes`) |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.2.2 (Equations 7:4.2.8–7:4.2.9).

### Changes from SWAT 2009

SWAT+ replaces linear `k_p,sed` degradation (`sedpst_rea`) with exact exponential survival `decay_b` driven by `ben_hlife` (`pesticide.pes`), adds optional `temp_decay == 1` adjustment using channel water temperature `temp_wat`, and adds benthic daughter metabolite formation.
