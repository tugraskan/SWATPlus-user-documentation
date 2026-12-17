# Degradation

Pesticides in both particulate and dissolved forms in the benthic sediment layer are subject to degradation:

$$pst_{\text{deg,sed}} = k_{p,\text{sed}} \cdot pst_{\text{lksed}} \qquad \text{8:4.2.8}$$

where $pst_{\text{deg,sed}}$ is the amount of pesticide removed from sediment via degradation ($\text{mg pst}$), $k_{p,\text{sed}}$ is the sediment degradation rate constant ($\text{day}^{-1}$), and $pst_{\text{lksed}}$ is the pesticide mass in sediment ($\text{mg pst}$). The rate constant is related to the sediment half-life:

$$k_{p,\text{sed}} = \frac{0.693}{t_{1/2,\text{sed}}} \qquad \text{8:4.2.9}$$

where $t_{1/2,\text{sed}}$ is the sediment half-life ($\text{days}$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` uses exact daily exponential survival `pestcp(ipest_db)%decay_b = exp(-0.693 / ben_hlife)`, but computes benthic daughter metabolite formation from water-column `%react` and adds cumulative `%metab` rather than `%metab_bot`).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) evaluates benthic decay whenever `tpest2 > 1.e-12`, logs `react_bot`, and loops over daughter metabolites:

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Benthic survival factor | `pestcp(ipest_db)%decay_b` | `Exp(-0.693 / ben_hlife)` from [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) |
| Decayed sediment mass | `pest_init - pest_end` | Recorded in `respst_d(jres)%pest(ipst)%react_bot` |
| Daughter metabolite wiring | Uses `%react` and `%metab` | Erroneously adds water-column `%react` (`#L156`) in `res_pest`; see [pest\_metabolite.pes](../../../../introduction-1/databases/pest_metabolite.pes/README.md) |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
