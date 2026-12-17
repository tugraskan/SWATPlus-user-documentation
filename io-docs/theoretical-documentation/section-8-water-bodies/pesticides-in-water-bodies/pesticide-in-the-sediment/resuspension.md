# Resuspension

Pesticide in the sediment layer is available for resuspension into the overlying water column:

$$pst_{\text{rsp,wtr}} = v_r \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}} \qquad \text{8:4.2.10}$$

where $pst_{\text{rsp,wtr}}$ is the mass of pesticide resuspended ($\text{mg pst}$), $v_r$ is the resuspension velocity ($\text{m/day}$), $SA$ is the water body surface area ($\text{m}^2$), $pst_{\text{lksed}}$ is the mass of pesticide in the sediment ($\text{mg pst}$), and $V_{\text{tot}}$ is the sediment-layer volume ($\text{m}^3$):

$$V_{\text{tot}} = SA \cdot D_{\text{sed}} \qquad \text{8:4.2.11}$$

where $D_{\text{sed}}$ is the depth of the active sediment layer ($\text{m}$). Mass resuspended from sediment is added to the water layer.

### Source Code Implementation

**Classification: Directly implemented (`res_pest` cancels `SA` from `SA / (SA * D_sed)`, evaluates `aq_resus * tpest2 / ben_act_dep` capped at `tpest2`, transfers mass to `tpest1`, and logs `resus`).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) executes Equations 8:4.2.10–8:4.2.11 identically:

[res_pest.f90#L111-L121](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L111-L121)

```fortran
        !! determine pesticide resuspended into lake water
        resuspst = pestdb(ipest_db)%aq_resus * tpest2 / pestdb(ipest_db)%ben_act_dep
        if (resuspst > tpest2) then
          resuspst = tpest2
          tpest2 = 0.
          tpest1 = tpest1 + resuspst
        else
          tpest2 = tpest2 - resuspst
          tpest1 = tpest1 + resuspst
        end if
        respst_d(jres)%pest(ipst)%resus = resuspst
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $v_r$ (`m/day`) | `pestdb(ipest_db)%aq_resus` | [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) in `pesticide.pes` |
| $D_{\text{sed}}$ (`m`) | `pestdb(ipest_db)%ben_act_dep` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |
| Resuspended mass $pst_{\text{rsp,wtr}}$ | `min(tpest2, aq_resus * tpest2 / ben_act_dep)` | Moved from `tpest2` to `tpest1` in `res_pest` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
