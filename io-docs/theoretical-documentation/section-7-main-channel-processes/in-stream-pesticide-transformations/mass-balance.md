# Mass Balance

Individual transformation and transport fluxes combine into daily mass balances for the well-mixed stream water layer and the underlying well-mixed active sediment layer:

$$
\Delta pst_{\text{rchwtr}} = pst_{\text{in}} - pst_{\text{o}} - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}} \qquad \text{7:4.3.1}
$$

where:

- $\Delta pst_{\text{rchwtr}}$ and $\Delta pst_{\text{rchsed}}$ are daily changes in pesticide mass in the water and sediment layers ($\text{mg pst}$).
- $pst_{\text{in}}$ is incoming pesticide mass transported into the reach segment ($\text{mg pst}$).
- $pst_{\text{o}}$ is the dissolved and particulate pesticide removed via outflow ($\text{mg pst}$).
- $pst_{\text{deg,wtr}}$ and $pst_{\text{deg,sed}}$ are water and sediment degradation losses ($\text{mg pst}$).
- $pst_{\text{vol,wtr}}$ is water-column volatilization loss ($\text{mg pst}$).
- $pst_{\text{stl,wtr}}$ and $pst_{\text{rsp,wtr}}$ are settling and resuspension exchanges ($\text{mg pst}$).
- $pst_{\text{dif}}$ is water-sediment dissolved diffusion transfer ($\text{mg pst}$).

$$
\Delta pst_{\text{rchsed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \pm pst_{\text{dif}} \qquad \text{7:4.3.2}
$$

where:

- $\Delta pst_{\text{rchwtr}}$ and $\Delta pst_{\text{rchsed}}$ are daily changes in pesticide mass in the water and sediment layers ($\text{mg pst}$).
- $pst_{\text{deg,wtr}}$ and $pst_{\text{deg,sed}}$ are water and sediment degradation losses ($\text{mg pst}$).
- $pst_{\text{stl,wtr}}$ and $pst_{\text{rsp,wtr}}$ are settling and resuspension exchanges ($\text{mg pst}$).
- $pst_{\text{bur}}$ is permanent burial loss from active bed sediment ($\text{mg pst}$).
- $pst_{\text{dif}}$ is water-sediment dissolved diffusion transfer ($\text{mg pst}$).

Daughter compounds formed from a parent add to the mass of the layer in which they form. The processes act one after another, so each loss is calculated from the mass left by the previous process.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.3.1 Water layer balance | $\Delta pst_{\text{rchwtr}} = pst_{\text{in}} - pst_{\text{o}} - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}}$ | **Modified**. The processes are applied in sequence. The code adds daughter formation. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L71-L89) [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L238-L250) |
| 7:4.3.2 Bed layer balance | $\Delta pst_{\text{rchsed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \pm pst_{\text{dif}}$ | **Modified**. The processes are applied in sequence. The code adds daughter formation and transfers from the water layer at negligible flow or above solubility. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L160-L212) [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L214-L244) |

Incoming water-column pesticide mass assembly (`chpstmass = pstin + ch_water`), benthic mass retrieval (`sedpstmass = ch_benthic`), and trace-mass cutoff (`< 1.e-12`) execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L71-L89):

```fortran
        !! pesticide transported into reach during day
        pstin = hcs1%pest(ipest)

        !! calculate mass of pesticide in reach
        chpstmass = pstin + ch_water(jrch)%pest(ipest)

        !! calculate mass of pesticide in bed sediment
        sedpstmass = ch_benthic(jrch)%pest(ipest)

        if (chpstmass + sedpstmass < 1.e-12) then
          ch_water(jrch)%pest(ipest) = 0.
          ch_benthic(jrch)%pest(ipest) = 0.
          !! BUG FIX
          !! zero outflow/accumulators so values from a previous channel
          !! are not forwarded downstream or into basin totals
          hcs2%pest(ipest) = 0.
          chpst%pest(ipest) = ch_pestbz
          cycle
        end if
```

After all transformation, transport, and benthic decay steps complete, post-process water and bed storage pools are updated (collapsing water-layer pesticide into benthic sediment whenever `wtrin <= 1.e-6` $\text{m}^3$) in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L238-L244):

```fortran
        !! set new pesticide mass of (in + store) after processes
        if (wtrin > 1.e-6) then
          hcs1%pest(ipest) = chpstmass
        else
          sedpstmass = sedpstmass + chpstmass
        end if
        ch_benthic(jrch)%pest(ipest) = sedpstmass
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming mass $pst_{\text{in}}$ (mg) | `hcs1%pest(ipest)` | Incoming hydrograph of the reach |
| Outflow $pst_{\text{o}}$ (mg) | `hcs2%pest(ipest)` | [Outflow](pesticide-in-the-water/outflow.md) |
| Degradation $pst_{\text{deg,wtr}}$, $pst_{\text{deg,sed}}$ (mg) | `chpst%pest(ipest)%react`, `react_bot` | [Water](pesticide-in-the-water/degradation.md), [bed sediment](pesticide-in-the-sediment/degradation.md) |
| Volatilization $pst_{\text{vol,wtr}}$ (mg) | `chpst%pest(ipest)%volat` | [Volatilization](pesticide-in-the-water/volatilization.md) |
| Settling $pst_{\text{stl,wtr}}$, resuspension $pst_{\text{rsp,wtr}}$ (mg) | `chpst%pest(ipest)%settle`, `resus` | [Settling](pesticide-in-the-water/settling.md), [Resuspension](pesticide-in-the-sediment/resuspension.md) |
| Diffusion $pst_{\text{dif}}$, burial $pst_{\text{bur}}$ (mg) | `chpst%pest(ipest)%difus`, `bury` | [Diffusion](pesticide-in-the-sediment/diffusion.md), [Burial](pesticide-in-the-sediment/burial.md) |
| Changes $\Delta pst_{\text{rchwtr}}$, $\Delta pst_{\text{rchsed}}$ (mg) | Changes in `ch_water(jrch)%pest`, `ch_benthic(jrch)%pest` | Result of the sequence |

### Changes from SWAT 2009

SWAT+ keeps the two-layer balance. It combines dissolved and particulate outflow, adds daughter compounds, and sets a combined mass below $10^{-12}$ mg to zero.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.3, Eq. 7:4.3.1–7:4.3.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
