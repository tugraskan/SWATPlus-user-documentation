# Degradation

Pesticides in both the particulate and dissolved forms in the water column are subject to chemical and biological degradation. SWAT+ also routes a portion of degraded parent pesticide mass into daughter metabolites scaled by the aquatic formation fraction and the daughter-to-parent molecular weight ratio.

SWAT+ computes daily water-column pesticide degradation using exact first-order exponential decay over the one-day time step:

$$pst_{\text{deg,wtr}} = pst_{\text{lkwtr}} \cdot \left(1 - \exp(-k_{p,\text{aq}})\right) \qquad \text{8:4.1.5}$$

where:

- $pst_{\text{deg,wtr}}$ is the amount of pesticide removed from the water via degradation during the day ($\text{kg}$),
- $pst_{\text{lkwtr}}$ is the amount of pesticide in the water before degradation ($\text{kg}$), and
- $k_{p,\text{aq}}$ is the first-order rate constant for degradation or removal of pesticide in water ($\text{day}^{-1}$).

The rate constant is related to the aqueous half-life:

$$k_{p,\text{aq}} = \frac{0.693}{t_{1/2,\text{aq}}} \qquad \text{8:4.1.6}$$

where:

- $k_{p,\text{aq}}$ is the first-order rate constant for degradation or removal of pesticide in water ($\text{day}^{-1}$), and
- $t_{1/2,\text{aq}}$ is the aqueous half-life for the pesticide ($\text{days}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.1.5 Exponential daily water decay | $pst_{\text{deg,wtr}} = pst_{\text{lkwtr}}\,(1 - \exp(-k_{p,\text{aq}}))$ | **Exact match in `res_pest`** (`pest_end = tpest1 * decay_a`, `react = pest_init - pest_end`, evaluated when `tpest1 > 1.e-12`), without temperature adjustment; daughter metabolite loop has multiple wiring defects |
| 8:4.1.6 Rate constant from half-life | $k_{p,\text{aq}} = 0.693 / t_{1/2,\text{aq}}$ | **Precomputed inside `decay_a` in `pest_parm_read`** (`exp_w(-.693 / aq_hlife)` when `aq_hlife > 0.`, else `0.`; not recomputed if `pst_aq_hlife` is calibrated) |

During database initialization, [`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90) precomputes the daily aqueous survival factor `pestcp(ip)%decay_a` from [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) (`pestdb(ip)%aq_hlife`) in `pesticide.pes`, setting `decay_a = 0.` (100% single-day removal) whenever `aq_hlife <= 0.`:

[pest_parm_read.f90#L69-L73](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73)

```fortran
          if (pestdb(ip)%aq_hlife > 0.) then
            pestcp(ip)%decay_a = exp_w(-.693 / pestdb(ip)%aq_hlife)
          else
            pestcp(ip)%decay_a = 0.
          endif
```

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), water-column degradation executes first in the daily process sequence whenever `pest_init > 1.e-12`, logs `react`, and loops over daughter metabolites defined in [pest\_metabolite.pes](../../../../introduction-1/databases/pest_metabolite.pes/README.md):

[res_pest.f90#L72-L87](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L72-L87)

```fortran
        !! determine pesticide lost through reactions in water layer
        pest_init = tpest1
        if (pest_init > 1.e-12) then
          pest_end = tpest1 * pestcp(ipest_db)%decay_a
          tpest1 = pest_end
          respst_d(jres)%pest(ipst)%react = pest_init - pest_end
          !! add decay to daughter pesticides
          do imeta = 1, pestcp(ipest_db)%num_metab
            ipseq = pestcp(ipest_db)%daughter(imeta)%num
            ipdb = cs_db%pest_num(ipseq)
            mol_wt_rto = pestdb(ipdb)%mol_wt / pestdb(ipest_db)%mol_wt
            respst_d(jres)%pest(ipseq)%metab = respst_d(jres)%pest(ipseq)%metab + respst_d(jres)%pest(ipst)%react *     &
                                           pestcp(ipest_db)%daughter(imeta)%soil_fr * mol_wt_rto
            res_water(jres)%pest(ipseq) = res_water(jres)%pest(ipseq) + respst_d(jres)%pest(ipseq)%metab
          end do
        end if
```

By source reading, five code-level behaviors and suspected defects affect water-column degradation in `res_pest`:

- **Initialization, volume gate, and numerical floors:** Once a reservoir reaches its operational date ([`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44), [`res_control.f90#L218`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L218)), `res_pest` runs only when `res(jres)%flo > 1.` cubic meters ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)); when `res(jres)%flo <= 1.` cubic meters, `res_pest` skips the loop without zeroing `respst_d`, leaving prior-day diagnostics in memory. At [`res_pest.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L48), `tpest1 = obcs(icmd)%hin(1)%pest(ipst) + res_water(jres)%pest(ipst)`, and degradation runs only when `pest_init > 1.e-12` ([`res_pest.f90#L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L74)). Nonpositive `aq_hlife` sets `decay_a = 0.`, and `exp_w` floors arguments below `-80.` to `0.` ([`utils.f90#L140-L141`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/utils.f90#L140-L141)).
- **No temperature adjustment:** Unlike channel water-column decay ([`ch_rtpest.f90#L123-L127`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L123-L127)), `res_pest` always applies the fixed `pestcp(ipest_db)%decay_a` and ignores `bsn_prm%temp_decay`.
- **Calibration disconnect for `pst_aq_hlife`:** Startup runs `proc_db` ([`main.f90.in#L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L42)) before `proc_cal` ([`main.f90.in#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)). Calibrating `pst_aq_hlife` in [`cal_parm_select.f90#L654-L656`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L654-L656) updates `pestdb(ielem)%aq_hlife` without recomputing `pestcp(ielem)%decay_a`, so by source reading `pst_aq_hlife` calibration has no effect on reservoir water-column degradation.
- **Daughter metabolite wiring defects ([`res_pest.f90#L79-L86`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L79-L86)):** The daughter loop adds cumulative `respst_d(jres)%pest(ipseq)%metab` (which is never zeroed daily in [`res_pesticide_output.f90#L41-L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_output.f90#L41-L42) and is also shared with the benthic branch at [`res_pest.f90#L156`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L156)) directly into `res_water(jres)%pest(ipseq)` rather than adding only the daily increment; scales formation by [soil\_fr](../../../../introduction-1/databases/pest_metabolite.pes/soil_fr.md) rather than [aq\_fr](../../../../introduction-1/databases/pest_metabolite.pes/aq_fr.md); lacks guards for `ipseq == 0` ([`pest_metabolite_read.f90#L67-L71`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_metabolite_read.f90#L67-L71)) or nonpositive parent [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md); and updates `res_water(jres)%pest(ipseq)` inside the sequential `ipst` loop ([`res_pest.f90#L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L42)), making same-day versus next-day daughter decay depend on pesticide ordering in `constituents.cs`.
- **Unit comment mismatch:** Comments at [`res_pest.f90#L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L16) and [`res_pest.f90#L27-L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L27-L28) retain `mg pst` / `mg`, whereas [`res_pesticide_module.f90#L9-L10`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L9-L10) and [`res_pesticide_module.f90#L49-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L49-L50) declare and print the same unscaled quantities (`react_h2o_kg`, `metab_h2o_kg`) in `kg`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{deg,wtr}}$ | `respst_d(jres)%pest(ipst)%react = pest_init - pest_end` | Water-column reaction loss recorded in [`res_pest.f90#L77`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L77) when `pest_init > 1.e-12` (`kg`, commented as `mg pst`) |
| $pst_{\text{lkwtr}}$ | `tpest1` (`pest_init` before decay) | Sum of incoming `obcs(icmd)%hin(1)%pest(ipst)` and stored `res_water(jres)%pest(ipst)` at [`res_pest.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L48) |
| $k_{p,\text{aq}}$ | Precomputed inside `pestcp(ipest_db)%decay_a` | `exp_w(-.693 / pestdb(ip)%aq_hlife)` in [`pest_parm_read.f90#L69-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73) (`0.` if `aq_hlife <= 0.`) |
| $t_{1/2,\text{aq}}$ | `pestdb(ipest_db)%aq_hlife` ($\text{days}$) | Input column [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) in `pesticide.pes` (field `aq_hlife` in [`pesticide_data_module.f90#L12`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L12)) |

### Changes from SWAT 2009

SWAT 2009 (§8:4.1.2, former Equations 8:4.1.6–8:4.1.7, renumbered here to 8:4.1.5–8:4.1.6) used the linearized daily loss $k_{p,\text{aq}} \cdot pst_{\text{lkwtr}}$ from a per-reservoir `.lwq` reaction rate (`LKPST_REA`) and expressed pesticide masses as $\text{mg pst}$. SWAT+ replaces that linear step with exact daily exponential survival `exp_w(-.693 / aq_hlife)` read from the shared `pesticide.pes` database (`0.` survival when `aq_hlife <= 0.`), skips decay when `tpest1 <= 1.e-12`, omits temperature adjustment, carries pesticide mass in kilograms (`kg`), and adds a daughter-metabolite transfer loop (subject to the `res_pest` wiring defects noted above).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.2, Eqs. 8:4.1.6–8:4.1.7. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=581)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
