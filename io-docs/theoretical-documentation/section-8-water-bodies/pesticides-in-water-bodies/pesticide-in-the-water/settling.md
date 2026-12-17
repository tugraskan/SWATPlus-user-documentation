# Settling

Pesticide in the particulate phase may be removed from the water layer by settling, which transfers pesticide from the water to the sediment layer:

$$pst_{\text{stl,wtr}} = v_s \cdot SA \cdot \frac{F_p \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.13}$$

where $pst_{\text{stl,wtr}}$ is the mass of pesticide removed from the water due to settling ($\text{mg pst}$), $v_s$ is the settling velocity ($\text{m/day}$), $SA$ is the surface area of the water body ($\text{m}^2$), $F_p$ is the particulate fraction, $pst_{\text{lkwtr}}$ is the mass of pesticide in the water ($\text{mg pst}$), and $V$ is the water volume ($\text{m}^3$).

### Source Code Implementation

**Classification: Directly implemented (`res_pest` evaluates `aq_settle * fp1 * tpest1 / depth` with a `tpest1` cap, transfers settled mass from `tpest1` to benthic `tpest2`, and logs `settle`).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) computes settling after degradation and volatilization using `SA / V = 1 / depth`:

[res_pest.f90#L99-L109](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L99-L109)

```fortran
        !! determine amount of pesticide settling to sediment layer
        setlpst = pestdb(ipest_db)%aq_settle * fp1 * tpest1 / depth
        if (setlpst > tpest1) then
          setlpst = tpest1
          tpest1 = 0.
          tpest2 = tpest2 + setlpst
        else
          tpest1 = tpest1 - setlpst
          tpest2 = tpest2 + setlpst
        end if
        respst_d(jres)%pest(ipst)%settle = setlpst
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $v_s$ (`m/day`) | `pestdb(ipest_db)%aq_settle` | [aq\_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) in `pesticide.pes` |
| Settled mass $pst_{\text{stl,wtr}}$ | `min(tpest1, aq_settle * fp1 * tpest1 / depth)` | Subtracted from `tpest1` and added to `tpest2` in `res_pest` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
