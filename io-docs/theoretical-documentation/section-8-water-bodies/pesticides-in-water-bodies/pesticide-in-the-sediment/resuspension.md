# Resuspension

Pesticide in the sediment layer is available for resuspension into the overlying water column:

$$pst_{\text{rsp,wtr}} = v_r \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}} \qquad \text{8:4.2.10}$$

where:

- $pst_{\text{rsp,wtr}}$ is the mass of pesticide resuspended ($\text{kg}$),
- $v_r$ is the resuspension velocity ($\text{m/day}$),
- $SA$ is the water body surface area ($\text{m}^2$),
- $pst_{\text{lksed}}$ is the mass of pesticide in the sediment ($\text{kg}$), and
- $V_{\text{tot}}$ is the sediment-layer volume ($\text{m}^3$).

The volume of the active sediment layer is defined as:

$$V_{\text{tot}} = SA \cdot D_{\text{sed}} \qquad \text{8:4.2.11}$$

where:

- $V_{\text{tot}}$ is the sediment-layer volume ($\text{m}^3$),
- $SA$ is the water body surface area ($\text{m}^2$), and
- $D_{\text{sed}}$ is the depth of the active sediment layer ($\text{m}$).

Mass resuspended from sediment is added to the water layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Benthic pesticide resuspension | 8:4.2.10 | Calculated in `res_pest` as `aq_resus * tpest2 / ben_act_dep`, limited to `tpest2`; see known implementation issues below |
| Active sediment volume | 8:4.2.11 | Not stored; surface area cancels when substituted into Equation 8:4.2.10 |

Substituting Equation 8:4.2.11 into Equation 8:4.2.10 cancels the surface area, so only the resuspension velocity and the active sediment depth enter the calculation:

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
| $pst_{\text{rsp,wtr}}$ | `resuspst` | Calculated in `res_pest` (`kg`) |
| $v_r$ | `pestdb(ipest_db)%aq_resus` | Input column [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) in `pesticide.pes` |
| $SA$ | Cancels | Not used |
| $pst_{\text{lksed}}$ | `tpest2` | Stored benthic mass after settling |
| $V_{\text{tot}}$ | Cancels with $SA$ | Not stored |
| $D_{\text{sed}}$ | `pestdb(ipest_db)%ben_act_dep` | Input column [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Active layer depth is not checked:** `res_pest` divides by `ben_act_dep` with no positive check ([`res_pest.f90#L112`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L112)). If the depth is zero, any positive resuspension moves the whole sediment pool to the water; if the sediment pesticide or velocity is also zero, the result is invalid (NaN). A negative depth or velocity moves pesticide the wrong way (from source reading).

</details>

### Changes from SWAT 2009

- The resuspension velocity and active sediment depth come from the shared [pesticide.pes](../../../../introduction-1/databases/pesticide.pes/README.md) database (`aq_resus`, `ben_act_dep`) instead of the lake water-quality file.
- Pesticide mass is carried in kilograms, and daily resuspension is limited to the pesticide in the sediment.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.3, Eqs. 8:4.2.10–8:4.2.11, pp. 557–558. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=586)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
