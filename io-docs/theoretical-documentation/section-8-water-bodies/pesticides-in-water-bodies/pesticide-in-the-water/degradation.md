# Degradation

Pesticides in both the particulate and dissolved forms are subject to degradation. The amount of pesticide removed from the water via degradation is:

$$pst_{\text{deg,wtr}} = k_{p,\text{aq}} \cdot pst_{\text{lkwtr}} \qquad \text{8:4.1.6}$$

where $pst_{\text{deg,wtr}}$ is the amount of pesticide removed from the water via degradation ($\text{mg pst}$), $k_{p,\text{aq}}$ is the rate constant for degradation or removal of pesticide in water ($\text{day}^{-1}$), and $pst_{\text{lkwtr}}$ is the amount of pesticide in the water at the beginning of the day ($\text{mg pst}$). The rate constant is related to the aqueous half-life:

$$k_{p,\text{aq}} = \frac{0.693}{t_{1/2,\text{aq}}} \qquad \text{8:4.1.7}$$

where $t_{1/2,\text{aq}}$ is the aqueous half-life for the pesticide ($\text{days}$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` evaluates exact daily exponential survival `pestcp(ipest_db)%decay_a = exp(-0.693 / aq_hlife)` whenever `tpest1 > 1.e-12` and transfers decayed parent mass into daughter metabolites, though adding cumulative `%metab` across updates).**

In [res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), remaining water-column pesticide after one day is `tpest1 * pestcp(ipest_db)%decay_a` (precomputed from [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) in `pest_parm_read`, floored to `0.` if `aq_hlife <= 0.`), and decayed mass is converted into daughters via `mol_wt_rto` and `soil_fr` ([pest\_metabolite.pes](../../../../introduction-1/databases/pest_metabolite.pes/README.md)):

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

By source reading, note that `res_pest` adds cumulative `respst_d(jres)%pest(ipseq)%metab` directly into `res_water(jres)%pest(ipseq)` (never zeroed daily in `res_pest`), causing repeated accumulation when multiple parents or days generate a daughter, and scales daughter formation by `soil_fr` rather than `aq_fr`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Water survival factor | `pestcp(ipest_db)%decay_a` | `Exp(-0.693 / aq_hlife)` from [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) (`0.` if `<= 0.`) |
| Decayed mass $pst_{\text{deg,wtr}}$ | `pest_init - pest_end` | Recorded in `respst_d(jres)%pest(ipst)%react` (`> 1.e-12` threshold) |
| Daughter metabolite yield | `soil_fr * mol_wt_rto` | [pest\_metabolite.pes](../../../../introduction-1/databases/pest_metabolite.pes/README.md) (`res_water` adds cumulative `%metab`) |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
