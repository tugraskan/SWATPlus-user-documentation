# Burial

Pesticide in the active benthic sediment layer can be permanently lost from the modeled stream system via deep burial beneath accreting sediment. Daily burial removal depends on burial velocity $v_b$ ($\text{m/day}$), active sediment layer thickness $D_{\text{sed}}$ ($\text{m}$), and current benthic pesticide mass $pst_{\text{rchsed}}$ ($\text{mg pst}$):

$$
pst_{\text{bur}} = \frac{v_b}{D_{\text{sed}}}\,pst_{\text{rchsed}} \qquad \text{7:4.2.7}
$$

where:

- $pst_{\text{bur}}$ is pesticide mass permanently buried per day ($\text{mg pst}$).
- $v_b$ is the burial velocity ($\text{m/day}$).
- $D_{\text{sed}}$ is the thickness of the active sediment layer ($\text{m}$).
- $pst_{\text{rchsed}}$ is the pesticide mass in the active layer ($\text{mg pst}$).

The loss cannot exceed the pesticide mass in the active layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.2.7 Burial | $pst_{\text{bur}} = \frac{v_b}{D_{\text{sed}}}\,pst_{\text{rchsed}}$ | **Direct**. Limited to the bed mass. A layer thickness of zero would cause a division by zero. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L192-L199) |

Daily active-bed burial removal (`bury`), bounded by available `sedpstmass`, executes in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L192-L199):

```fortran
          !! calculate removal of pesticide from active sediment layer by burial
          chpst%pest(ipest)%bury = pestdb(jpst)%ben_bury * sedpstmass / pestdb(jpst)%ben_act_dep
          if (chpst%pest(ipest)%bury > sedpstmass) then
            chpst%pest(ipest)%bury = sedpstmass
            sedpstmass = 0.
          else
            sedpstmass = sedpstmass - chpst%pest(ipest)%bury
          end if
```

Because `ben_act_dep` is read from `pesticide.pes` without a `> 0.` guard here, entering zero active sediment thickness would divide by zero.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Burial velocity $v_b$ (m/day) | `pestdb(jpst)%ben_bury` | [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) in `pesticide.pes` |
| Layer thickness $D_{\text{sed}}$ (m) | `pestdb(jpst)%ben_act_dep` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |
| Bed-layer mass $pst_{\text{rchsed}}$ (mg) | `sedpstmass` | Current value after the preceding processes |
| Buried mass $pst_{\text{bur}}$ (mg) | `chpst%pest(ipest)%bury` | Calculated |

### Changes from SWAT 2009

SWAT+ keeps the burial equation. It reads the velocity and the layer thickness for each compound instead of each reach.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.2.5, Eq. 7:4.2.13 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
