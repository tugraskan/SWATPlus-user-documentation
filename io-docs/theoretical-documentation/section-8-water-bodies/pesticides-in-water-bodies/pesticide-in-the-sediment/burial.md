# Burial

Pesticide in the sediment layer may be lost permanently from the active layer by burial:

$$pst_{\text{bur}} = v_b \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}} \qquad \text{8:4.2.14}$$

where $pst_{\text{bur}}$ is the amount of pesticide removed from sediment via burial ($\text{mg pst}$), $v_b$ is the burial velocity ($\text{m/day}$), $SA$ is the water body surface area ($\text{m}^2$), $pst_{\text{lksed}}$ is the pesticide mass in sediment ($\text{mg pst}$), and $V_{\text{tot}}$ is the active sediment-layer volume ($\text{m}^3$).

### Source Code Implementation

**Classification: Directly implemented (`res_pest` cancels `SA` from `SA / (SA * D_sed)`, evaluates `ben_bury * tpest2 / ben_act_dep` capped at `tpest2`, deducts from `tpest2`, and logs `bury`).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) implements Equation 8:4.2.14 directly after benthic decay:

[res_pest.f90#L162-L170](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L162-L170)

```fortran
        !! determine pesticide lost from sediment by burial
        bury = pestdb(ipest_db)%ben_bury * tpest2 / pestdb(ipest_db)%ben_act_dep
        if (bury > tpest2) then
          bury = tpest2
          tpest2 = 0.
        else
          tpest2 = tpest2 - bury
        end if
        respst_d(jres)%pest(ipst)%bury = bury
```

Table 8:4-2 reconciles legacy `.lwq` sediment pesticide variable names against SWAT+ `pesticide.pes` inputs.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `LKPST_KOC` ($K_{\text{oc}}$) | `pestdb(ipest_db)%koc` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| `LKSPST_REA` ($t_{1/2,\text{sed}}$, `day`) | `pestdb(ipest_db)%ben_hlife` | [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) (`decay_b` in `pesticide.pes`) |
| `LKPST_RSP` ($v_r$, `m/day`) | `pestdb(ipest_db)%aq_resus` | [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) in `pesticide.pes` |
| `LKSPST_ACT` ($D_{\text{sed}}$, `m`) | `pestdb(ipest_db)%ben_act_dep` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |
| `LKPST_MIX` ($MW$ for $v_d$) | `pestdb(ipest_db)%mol_wt` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` |
| `LKSPST_BRY` ($v_b$, `m/day`) | `pestdb(ipest_db)%ben_bury` | [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) in `pesticide.pes` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
