# Burial

Pesticide in the sediment layer may be lost permanently from the active layer by burial:

$$pst_{\text{bur}} = v_b \cdot SA \cdot \frac{pst_{\text{lksed}}}{V_{\text{tot}}} \qquad \text{8:4.2.14}$$

where:

- $pst_{\text{bur}}$ is the amount of pesticide removed from sediment via burial ($\text{kg}$),
- $v_b$ is the burial velocity ($\text{m/day}$),
- $SA$ is the water body surface area ($\text{m}^2$),
- $pst_{\text{lksed}}$ is the pesticide mass in sediment ($\text{kg}$), and
- $V_{\text{tot}}$ is the active sediment-layer volume ($\text{m}^3$), defined in [resuspension](resuspension.md) as the product of surface area and active sediment depth.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Benthic pesticide burial | 8:4.2.14 | Calculated in `res_pest` as `ben_bury * tpest2 / ben_act_dep`, limited to `tpest2`; see known implementation issues below |

Substituting the sediment-layer volume into Equation 8:4.2.14 cancels the surface area, so only the burial velocity and the active sediment depth enter the calculation:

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{bur}}$ | `bury` | Calculated in `res_pest` (`kg`) |
| $v_b$ | `pestdb(ipest_db)%ben_bury` | Input column [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) in `pesticide.pes` |
| $SA$ | Cancels | Not used |
| $pst_{\text{lksed}}$ | `tpest2` | Stored benthic mass after decay |
| $V_{\text{tot}}$ | Surface area times `ben_act_dep` | Input column [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Active layer depth is not checked:** `res_pest` divides by `ben_act_dep` with no positive check ([`res_pest.f90#L163`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L163)). If the depth is zero, any positive burial removes the whole sediment pool; if the sediment pesticide or burial velocity is also zero, the result is invalid (NaN). A negative depth or velocity moves pesticide the wrong way (from source reading).

</details>

### Changes from SWAT 2009

- The benthic pesticide inputs come from the shared `pesticide.pes` database and `sediment.res` instead of the lake water-quality file.
- Pesticide mass is carried in kilograms, and daily burial is limited to the pesticide in the sediment.

| SWAT 2009 `.lwq` variable | SWAT+ input column | SWAT+ input file |
| --- | --- | --- |
| `LKPST_KOC` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md), [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) | `pesticide.pes`, `sediment.res` |
| `LKSPST_REA` | [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) | `pesticide.pes` |
| `LKPST_RSP` | [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) | `pesticide.pes` |
| `LKSPST_ACT` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) | `pesticide.pes` |
| `LKPST_MIX` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md), [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) | `pesticide.pes`, `sediment.res` |
| `LKSPST_BRY` | [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) | `pesticide.pes` |

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.5, Eq. 8:4.2.14, p. 559. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=588)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
