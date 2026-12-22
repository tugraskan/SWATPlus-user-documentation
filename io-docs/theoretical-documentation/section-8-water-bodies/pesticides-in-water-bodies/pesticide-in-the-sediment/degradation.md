# Degradation

Pesticides in both the particulate and dissolved forms in the sediment layer are subject to degradation. In the linearized SWAT 2009 formulation, the amount of pesticide removed from the sediment via degradation is:

$$pst_{\text{deg,sed}} = k_{p,\text{sed}} \cdot pst_{\text{lksed}} \qquad \text{8:4.2.8}$$

where:

- $pst_{\text{deg,sed}}$ is the amount of pesticide removed from the sediment via degradation ($\text{mg pst}$),
- $k_{p,\text{sed}}$ is the rate constant for degradation or removal of pesticide in the sediment ($\text{day}^{-1}$), and
- $pst_{\text{lksed}}$ is the amount of pesticide in the sediment ($\text{mg pst}$).

The rate constant is related to the sediment half-life:

$$k_{p,\text{sed}} = \frac{0.693}{t_{1/2,\text{sed}}} \qquad \text{8:4.2.9}$$

where:

- $k_{p,\text{sed}}$ is the rate constant for degradation or removal of pesticide in the sediment ($\text{day}^{-1}$), and
- $t_{1/2,\text{sed}}$ is the sediment half-life for the pesticide ($\text{days}$).

In SWAT+, daily benthic pesticide degradation uses exact first-order exponential decay over the one-day time step:

$$pst_{\text{deg,sed}} = pst_{\text{lksed}} \cdot \left(1 - \exp(-k_{p,\text{sed}})\right) \qquad \text{8:4.2.10}$$

where:

- $pst_{\text{deg,sed}}$ is the amount of pesticide removed from the sediment via degradation during the day ($\text{mg pst}$),
- $pst_{\text{lksed}}$ is the amount of pesticide in the sediment before degradation ($\text{mg pst}$), and
- $k_{p,\text{sed}}$ is the sediment degradation rate constant from Equation 8:4.2.9 ($\text{day}^{-1}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.2.8 Linearized daily benthic decay | $pst_{\text{deg,sed}} = k_{p,\text{sed}}\,pst_{\text{lksed}}$ | **Replaced by exponential survival in `res_pest`** (evaluated when `tpest2 > 1.e-12`) |
| 8:4.2.9 Rate constant from half-life | $k_{p,\text{sed}} = 0.693 / t_{1/2,\text{sed}}$ | **Precomputed inside `decay_b` in `pest_parm_read`** (`exp_w(-.693 / ben_hlife)` when `ben_hlife > 0.`, else `0.`; not recomputed if `pst_ben_hlife` is calibrated) |
| 8:4.2.10 Exponential daily benthic decay | $pst_{\text{deg,sed}} = pst_{\text{lksed}}\,(1 - \exp(-k_{p,\text{sed}}))$ | **Exact match in `res_pest`** (`pest_end = tpest2 * decay_b`, `react_bot = pest_init - pest_end`), without temperature adjustment; daughter metabolite loop has multiple wiring defects |

During database initialization, [`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90) precomputes the daily benthic survival factor `pestcp(ip)%decay_b` from [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) (`pestdb(ip)%ben_hlife`) in `pesticide.pes`, setting `decay_b = 0.` (100% removal in one day) whenever `ben_hlife <= 0.`:

[pest_parm_read.f90#L74-L78](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L74-L78)

```fortran
          if (pestdb(ip)%ben_hlife > 0.) then
            pestcp(ip)%decay_b = exp_w(-.693 / pestdb(ip)%ben_hlife)
          else
            pestcp(ip)%decay_b = 0.
          endif
```

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), benthic decay executes after settling, resuspension, and diffusion whenever `tpest2 > 1.e-12`, logs `react_bot`, and loops over daughter metabolites defined in [pest\_metabolite.pes](../../../../introduction-1/databases/pest_metabolite.pes/README.md):

[res_pest.f90#L145-L160](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L145-L160)

```fortran
        !! determine pesticide lost from sediment by reactions
        pest_init = tpest2
        if (pest_init > 1.e-12) then
          pest_end = tpest2 * pestcp(ipest_db)%decay_b
          tpest2 = pest_end
          respst_d(jres)%pest(ipst)%react_bot = pest_init - pest_end
          !! add decay to daughter pesticides
          do imeta = 1, pestcp(ipest_db)%num_metab
            ipseq = pestcp(ipest_db)%daughter(imeta)%num
            ipdb = cs_db%pest_num(ipseq)
            mol_wt_rto = pestdb(ipdb)%mol_wt / pestdb(ipest_db)%mol_wt
            respst_d(jres)%pest(ipseq)%metab = respst_d(jres)%pest(ipseq)%metab + respst_d(jres)%pest(ipst)%react *     &
                                           pestcp(ipest_db)%daughter(imeta)%soil_fr * mol_wt_rto
            res_benthic(jres)%pest(ipseq) = res_benthic(jres)%pest(ipseq) + respst_d(jres)%pest(ipseq)%metab
          end do
        end if
```

By source reading, four code-level behaviors and suspected defects affect benthic degradation in `res_pest`:

- **No temperature adjustment:** Unlike channel benthic decay ([`ch_rtpest.f90#L218-L224`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L218-L224)), `res_pest` always applies the fixed `pestcp(ipest_db)%decay_b` and does not apply `bsn_prm%temp_decay` temperature adjustment.
- **Calibration disconnect for `pst_ben_hlife`:** Startup runs `proc_db` ([`main.f90.in#L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L42)) before `proc_cal` ([`main.f90.in#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)). Calibrating `pst_ben_hlife` in [`cal_parm_select.f90#L670-L672`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L670-L672) updates `pestdb(ielem)%ben_hlife` without recomputing `pestcp(ielem)%decay_b`, so by source reading `pst_ben_hlife` calibration has no effect on reservoir benthic decay.
- **Benthic metabolite loop wiring defects (`#L152-L159`):** The daughter loop multiplies by water-column decay `respst_d(jres)%pest(ipst)%react` (`#L77`) instead of benthic decay `%react_bot` (`#L150`), uses [soil\_fr](../../../../introduction-1/databases/pest_metabolite.pes/soil_fr.md) rather than [ben\_fr](../../../../introduction-1/databases/pest_metabolite.pes/ben_fr.md), accumulates into `%metab` instead of `%metab_bot` (leaving `metab_benth_kg` at `0.`), and adds cumulative `respst_d(jres)%pest(ipseq)%metab` (never zeroed daily in [`res_pesticide_output.f90#L41-L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_output.f90#L41-L42)) rather than the daily increment into `res_benthic(jres)%pest(ipseq)`.
- **Unit comment mismatch:** Comments in [`res_pest.f90#L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L17) retain `mg pst`, whereas [`res_pesticide_module.f90#L15-L19`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L15-L19) and [`res_pesticide_module.f90#L55-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L55-L59) declare and print the same unscaled quantities (`react_benth_kg`, `benthic_kg`) in `kg`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{deg,sed}}$ | `respst_d(jres)%pest(ipst)%react_bot = pest_init - pest_end` | Benthic reaction loss recorded in [`res_pest.f90#L150`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L150) when `pest_init > 1.e-12` |
| $pst_{\text{lksed}}$ | `tpest2` (`pest_init` before decay) | Initialized from `res_benthic(jres)%pest(ipst)` at [`res_pest.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L49) and updated sequentially by settling, resuspension, and diffusion |
| $k_{p,\text{sed}}$ | Precomputed inside `pestcp(ipest_db)%decay_b` | `exp_w(-.693 / pestdb(ip)%ben_hlife)` in [`pest_parm_read.f90#L74-L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L74-L78) (`0.` if `ben_hlife <= 0.`) |
| $t_{1/2,\text{sed}}$ | `pestdb(ipest_db)%ben_hlife` ($\text{days}$) | Input column [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) in `pesticide.pes` |

### Changes from SWAT 2009

SWAT 2009 used the linearized benthic decay loss $k_{p,\text{sed}} \cdot pst_{\text{lksed}}$ (Equation 8:4.2.8) from a per-reservoir `.lwq` sediment reaction rate constant. SWAT+ replaces that linear step with exact daily exponential survival `exp_w(-.693 / ben_hlife)` read from the shared `pesticide.pes` database (`0.` survival when `ben_hlife <= 0.`), skips decay when `tpest2 <= 1.e-12`, and adds a daughter metabolite transfer loop (whose reservoir benthic branch currently exhibits the wiring defects noted above).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.2, Eqs. 8:4.2.8–8:4.2.9. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=586)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
