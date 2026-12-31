# Degradation

Pesticides in both the particulate and dissolved forms in the sediment layer are subject to degradation. SWAT+ computes daily benthic pesticide degradation using exact first-order exponential decay over the one-day time step:

$$pst_{\text{deg,sed}} = pst_{\text{lksed}} \cdot \left(1 - \exp(-k_{p,\text{sed}})\right) \qquad \text{8:4.2.8}$$

where:

- $pst_{\text{deg,sed}}$ is the amount of pesticide removed from the sediment via degradation during the day ($\text{kg}$),
- $pst_{\text{lksed}}$ is the amount of pesticide in the sediment before degradation ($\text{kg}$), and
- $k_{p,\text{sed}}$ is the rate constant for degradation or removal of pesticide in the sediment ($\text{day}^{-1}$).

The rate constant is related to the sediment half-life:

$$k_{p,\text{sed}} = \frac{0.693}{t_{1/2,\text{sed}}} \qquad \text{8:4.2.9}$$

where:

- $k_{p,\text{sed}}$ is the rate constant for degradation or removal of pesticide in the sediment ($\text{day}^{-1}$), and
- $t_{1/2,\text{sed}}$ is the sediment half-life for the pesticide ($\text{days}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Exponential daily benthic decay | 8:4.2.8 | Direct in `res_pest` (`pest_end = tpest2 * decay_b`, evaluated when `tpest2 > 1.e-12`), without temperature adjustment; see known implementation issues below |
| Rate constant from half-life | 8:4.2.9 | Precomputed inside `decay_b` in `pest_parm_read`; see known implementation issues below |

During database initialization, [`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90) precomputes the daily benthic survival factor `pestcp(ip)%decay_b` from [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) (`pestdb(ip)%ben_hlife`) in `pesticide.pes`:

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

No temperature adjustment is applied, unlike channel sediment ([`ch_rtpest.f90#L218-L224`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L218-L224)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{deg,sed}}$ | `respst_d(jres)%pest(ipst)%react_bot` | Calculated in `res_pest` (`kg`) |
| $pst_{\text{lksed}}$ | `tpest2` | Stored benthic mass after settling, resuspension, and diffusion |
| $k_{p,\text{sed}}$ | Contained in `pestcp(ipest_db)%decay_b` | Calculated in `pest_parm_read` |
| $t_{1/2,\text{sed}}$ | `pestdb(ipest_db)%ben_hlife` | Input column [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) in `pesticide.pes` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (5)</summary>

* **Breakdown products use the water layer's decay:** the daughter mass is calculated from `%react` (water column) instead of `%react_bot` (sediment). When the water-column mass is at or below `1.e-12`, `%react` still holds an earlier day's value ([`res_pest.f90#L152-L158`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L152-L158)) (from source reading).
* **The wrong formation fraction is used:** formation is scaled by [soil\_fr](../../../../introduction-1/databases/pest_metabolite.pes/soil_fr.md) instead of [ben\_fr](../../../../introduction-1/databases/pest_metabolite.pes/ben_fr.md), with no guard for a missing daughter or a nonpositive parent `mol_wt` ([`res_pest.f90#L152-L157`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L152-L157)) (from source reading).
* **Breakdown products are added repeatedly:** `%metab` is a running total, shared with the water column, that is never cleared daily, and the whole total is added to `res_benthic` each day. The benthic output `%metab_bot` stays at zero ([`res_pest.f90#L156-L158`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L156-L158)) (from source reading).
* **Calibrating the sediment half-life has no effect:** `decay_b` is computed at startup, and calibrating `pst_ben_hlife` changes `ben_hlife` without recomputing it ([`pest_parm_read.f90#L74-L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L74-L78), [`cal_parm_select.f90#L670-L672`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L670-L672)) (from source reading).
* **A half-life of zero or less removes everything in one day:** `decay_b` is set to `0.` with no warning ([`pest_parm_read.f90#L74-L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L74-L78)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 (§8:4.2.2, former Eqs. 8:4.2.8–8:4.2.9) used the linearized daily loss $k_{p,\text{sed}} \cdot pst_{\text{lksed}}$ from a per-reservoir `.lwq` reaction rate and expressed pesticide masses in mg.
- SWAT+ replaces that linear step with exact daily exponential survival based on the half-life in the shared `pesticide.pes` database, skips decay when `tpest2 <= 1.e-12`, carries pesticide mass in kilograms (`kg`), and adds a daughter-metabolite transfer loop.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.2, Eqs. 8:4.2.8–8:4.2.9, p. 557. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=586)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
