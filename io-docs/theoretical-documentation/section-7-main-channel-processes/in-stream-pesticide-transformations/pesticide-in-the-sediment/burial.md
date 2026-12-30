# Burial

Pesticide in the active sediment layer can be buried below it as more sediment accumulates, and is then no longer available to the stream. The amount buried in a day is:

$$pst_{\text{bur}} = \frac{v_b}{D_{\text{sed}}}\,pst_{\text{rchsed}} \qquad \text{7:4.2.13}$$

where:

- $pst_{\text{bur}}$ is the pesticide removed by burial (mg).
- $v_b$ is the burial velocity (m/day).
- $D_{\text{sed}}$ is the depth of the active sediment layer (m).
- $pst_{\text{rchsed}}$ is the pesticide in the sediment before burial (mg).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Burial | 7:4.2.13 | Direct, limited to the pesticide in the sediment. |

After diffusion, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L193-L199) removes the buried amount:

[ch_rtpest.f90#L193-L199](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L193-L199)

```fortran
          chpst%pest(ipest)%bury = pestdb(jpst)%ben_bury * sedpstmass / pestdb(jpst)%ben_act_dep
          if (chpst%pest(ipest)%bury > sedpstmass) then
            chpst%pest(ipest)%bury = sedpstmass
            sedpstmass = 0.
          else
            sedpstmass = sedpstmass - chpst%pest(ipest)%bury
          end if
```

Burial is a full day's amount, whatever the travel time, and is calculated only on days with channel inflow. The buried pesticide leaves the simulation.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{bur}}$ | `chpst%pest(ipest)%bury` | Calculated above |
| $v_b$ | `pestdb(jpst)%ben_bury` | [ben_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) |
| $D_{\text{sed}}$ | `pestdb(jpst)%ben_act_dep` | [ben_act_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) |
| $pst_{\text{rchsed}}$ | `sedpstmass` | Sediment pesticide after diffusion |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **No guard on the active layer depth:** [`ch_rtpest.f90#L193`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L193) divides by [ben_act_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md); if it is zero the result is invalid, even when the burial velocity is also zero, so enter a positive depth for every simulated pesticide (from source reading).

</details>

### Changes from SWAT 2009

- The burial equation is unchanged.
- The SWAT 2009 channel inputs for sediment pesticide are now set for each pesticide or calculated:

| SWAT 2009 (.swq) | SWAT+ |
| --- | --- |
| CHPST_KOC | [soil_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md), with the sediment carbon content |
| SEDPST_REA | [ben_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) |
| CHPST_RSP | [aq_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) |
| SEDPST_ACT | [ben_act_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) |
| CHPST_MIX | Calculated from [mol_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) and porosity |
| SEDPST_BRY | [ben_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) |

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.2.5, equation 7:4.2.13 and Table 7:4-2, p. 501. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=529)
