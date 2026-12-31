# Degradation

Pesticides in both the particulate and dissolved forms in the water column are subject to chemical and biological degradation. SWAT+ also routes a portion of degraded parent pesticide mass into daughter metabolites scaled by a formation fraction and the daughter-to-parent molecular weight ratio.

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
| Exponential daily water decay | 8:4.1.5 | Direct in `res_pest` (`pest_end = tpest1 * decay_a`, `react = pest_init - pest_end`, evaluated when `tpest1 > 1.e-12`), without temperature adjustment; see known implementation issues below |
| Rate constant from half-life | 8:4.1.6 | Precomputed inside `decay_a` in `pest_parm_read` (`exp_w(-.693 / aq_hlife)` when `aq_hlife > 0.`, else `0.`); see known implementation issues below |

During database initialization, [`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90) precomputes the daily aqueous survival factor `pestcp(ip)%decay_a` from [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) (`pestdb(ip)%aq_hlife`) in `pesticide.pes`:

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

`res_pest` runs for a reservoir only when stored water exceeds 1 cubic meter ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)), and degradation runs only when the water-column mass exceeds `1.e-12`. The exponential function returns `0.` for arguments below `-80.` ([`utils.f90#L140-L141`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/utils.f90#L140-L141)). No temperature adjustment is applied, unlike the channel water column ([`ch_rtpest.f90#L123-L127`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L123-L127)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{deg,wtr}}$ | `respst_d(jres)%pest(ipst)%react = pest_init - pest_end` | Water-column reaction loss recorded in [`res_pest.f90#L77`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L77) when `pest_init > 1.e-12` (`kg`) |
| $pst_{\text{lkwtr}}$ | `tpest1` (`pest_init` before decay) | Sum of incoming `obcs(icmd)%hin(1)%pest(ipst)` and stored `res_water(jres)%pest(ipst)` at [`res_pest.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L48) |
| $k_{p,\text{aq}}$ | Precomputed inside `pestcp(ipest_db)%decay_a` | `exp_w(-.693 / pestdb(ip)%aq_hlife)` in [`pest_parm_read.f90#L69-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73) (`0.` if `aq_hlife <= 0.`) |
| $t_{1/2,\text{aq}}$ | `pestdb(ipest_db)%aq_hlife` ($\text{days}$) | Input column [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) in `pesticide.pes` (field `aq_hlife` in [`pesticide_data_module.f90#L12`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L12)) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Breakdown products are added repeatedly:** `respst_d%metab` keeps a running total that is never cleared daily, and the whole total is added to `res_water` each day ([`res_pest.f90#L79-L86`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L79-L86)) (from source reading).
* **The wrong formation fraction is used:** formation is scaled by `soil_fr` instead of `aq_fr`, with no guard for a missing daughter or a nonpositive parent `mol_wt` ([`res_pest.f90#L79-L85`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L79-L85)) (from source reading).
* **Calibrating the water half-life has no effect:** `decay_a` is computed at startup, and calibrating `pst_aq_hlife` changes `aq_hlife` without recomputing it ([`pest_parm_read.f90#L69-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73), [`cal_parm_select.f90#L654-L656`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L654-L656)) (from source reading).
* **A half-life of zero or less removes everything in one day:** `decay_a` is set to `0.` with no warning ([`pest_parm_read.f90#L69-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L69-L73)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 (§8:4.1.2, former Eqs. 8:4.1.6–8:4.1.7, renumbered here to 8:4.1.5–8:4.1.6) used the linearized daily loss $k_{p,\text{aq}} \cdot pst_{\text{lkwtr}}$ from a per-reservoir `.lwq` reaction rate (`LKPST_REA`) and expressed pesticide masses in mg.
- SWAT+ replaces that linear step with exact daily exponential survival `exp_w(-.693 / aq_hlife)` read from the shared `pesticide.pes` database, skips decay when `tpest1 <= 1.e-12`, omits temperature adjustment, carries pesticide mass in kilograms (`kg`), and adds a daughter-metabolite transfer loop.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.2, Eqs. 8:4.1.6–8:4.1.7, pp. 552–553. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=581)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
