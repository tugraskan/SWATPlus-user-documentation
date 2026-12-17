# Degradation

Both dissolved and particulate pesticide forms in the reach water column undergo chemical and biological degradation. In the linearized Chapra (1997) SWAT 2009 representation, daily degradation loss over flow duration $TT$ ($\text{days}$) is proportional to the first-order decay rate constant $k_{p,\text{aq}}$ ($1/\text{day}$):

$$pst_{\text{deg,wtr}} = k_{p,\text{aq}}\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.6}$$

where $pst_{\text{deg,wtr}}$ is pesticide mass removed from water by degradation ($\text{mg pst}$), and $pst_{\text{rchwtr}}$ is water-column pesticide mass at the beginning of the day ($\text{mg pst}$). The first-order decay constant is related to the aqueous half-life $t_{1/2,\text{aq}}$ ($\text{days}$):

$$k_{p,\text{aq}} = \frac{0.693}{t_{1/2,\text{aq}}} \qquad \text{7:4.1.7}$$

In SWAT+, rather than taking a linearized first-order step, channel routing applies exact exponential decay over travel time $t_{\text{day}}$ using the precomputed half-life survival factor $\exp(-\ln(2)/t_{1/2,\text{aq}})$ (or a temperature-adjusted survival factor when temperature decay is enabled) and adds transformed parent mass to daughter metabolites using aqueous formation fractions and molecular weight ratios.

### Source Code Implementation

**Classification: Extended implementation (`ch_rtpest` applies exponential `decay_a ** tday` or temperature-adjusted `decay_temp_adjust` decay plus daughter metabolite production).**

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

Notice that `pest_metabolite` transfers scale by `mol_wt(daughter) / mol_wt(parent)` without an explicit `mol_wt == 0.` or `ipseq == 0` guard (matching the metabolite lookup risk documented in `MODEL_ISSUES.md`).

Table: SWAT+ water-column pesticide degradation inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $t_{1/2,\text{aq}}$ ($\text{days}$) | `pestdb(jpst)%aq_hlife` | Aquatic half-life in [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) (`pesticide.pes`) |
| Daily survival factor | `pestcp(jpst)%decay_a`, `decay_t` | $\exp(-0.693/t_{1/2,\text{aq}})$ or temperature-adjusted `decay_temp_adjust` |
| Molecular weight ($\text{g/mol}$) | `pestdb%mol_wt` | Stoichiometric ratio in [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) (`pesticide.pes`) |
| Aqueous metabolite fraction | `pestcp(jpst)%daughter(imeta)%aq_fr` | Parent-to-daughter fraction in [aq\_fr](../../../../introduction-1/databases/pest_metabolite.pes/aq_fr.md) (`pest_metabolite.pes`) |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.1.2 (Equations 7:4.1.6–7:4.1.7).

### Changes from SWAT 2009

SWAT+ replaces linear `k_p,aq * tday` degradation (`chpst_rea`) with exact exponential survival `decay_a ** tday` driven by `aq_hlife` (`pesticide.pes`), adds optional temperature adjustment (`temp_decay == 1`), and simulates aqueous daughter metabolite generation (`pest_metabolite.pes`).
