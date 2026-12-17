# Outflow

Pesticide is removed from the water body in outflow in both dissolved and particulate phases:

$$pst_{\text{sol,o}} = Q \cdot \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.14}$$

$$pst_{\text{sorb,o}} = Q \cdot \frac{F_p \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.15}$$

where $pst_{\text{sol,o}}$ and $pst_{\text{sorb,o}}$ are dissolved and particulate pesticide removed via outflow ($\text{mg pst}$), $Q$ is the outflow volume ($\text{m}^3/\text{day}$), $F_d$ and $F_p$ are dissolved and particulate fractions, $pst_{\text{lkwtr}}$ is pesticide mass in the water ($\text{mg pst}$), and $V$ is water volume ($\text{m}^3$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` computes dissolved outflow `solpesto` per Equation 8:4.1.14, deducts `solpesto` from `tpest1` immediately, and then computes sorbed outflow `sorpesto` from the already-reduced `tpest1`).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) calculates `solpesto` and `sorpesto` from `ht2%flo / res(jres)%flo` and records both in `respst_d(jres)%pest(ipst)%sol_out` and `%sor_out`:

[res_pest.f90#L172-L190](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L172-L190)

```fortran
        !! calculate soluble pesticide transported out of reservoir
        solpesto = ht2%flo * fd1 * tpest1 / res(jres)%flo
        if (solpesto > tpest1) then
          solpesto = tpest1
          tpest1 = 0.
        else
          tpest1 = tpest1 - solpesto
        end if

        !! calculate sorbed pesticide transported out of reservoir
        sorpesto = ht2%flo * fp1 * tpest1 / res(jres)%flo
        if (sorpesto > tpest1) then
          sorpesto = tpest1
          tpest1 = 0.
        else
          tpest1 = tpest1 - sorpesto
        end if
        respst_d(jres)%pest(ipst)%sol_out = solpesto
        respst_d(jres)%pest(ipst)%sor_out = sorpesto
```

By source reading, subtracting `solpesto` from `tpest1` at line `178` before evaluating `sorpesto` at line `182` reduces `sorpesto` by the factor $(1 - F_d \cdot ht2\%\text{flo} / res\%\text{flo})$ relative to Equation 8:4.1.15. Table 8:4-1 reconciles legacy `.lwq` variable names against SWAT+ `pesticide.pes` inputs.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `LKPST_KOC` ($K_{\text{oc}}$) | `pestdb(ipest_db)%koc` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| `LKPST_REA` ($t_{1/2,\text{aq}}$, `day`) | `pestdb(ipest_db)%aq_hlife` | [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) (`decay_a` in `pesticide.pes`) |
| `LKPST_VOL` ($v_v$, `m/day`) | `pestdb(ipest_db)%aq_volat` | [aq\_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) in `pesticide.pes` |
| `LKPST_STL` ($v_s$, `m/day`) | `pestdb(ipest_db)%aq_settle` | [aq\_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) in `pesticide.pes` |
| $pst_{\text{sol,o}}$, $pst_{\text{sorb,o}}$ | `solpesto`, `sorpesto` | Sequential `tpest1` subtraction lowers `sorpesto` in `res_pest` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
