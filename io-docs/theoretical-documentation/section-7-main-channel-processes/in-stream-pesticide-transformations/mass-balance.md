# Mass Balance

Individual transformation and transport fluxes combine into daily mass balances for the well-mixed stream water layer and the underlying well-mixed active sediment layer:

$$\Delta pst_{\text{rchwtr}} = pst_{\text{in}} - \left(pst_{\text{sol,o}} + pst_{\text{sorb,o}}\right) - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}} \qquad \text{7:4.3.1}$$

$$\Delta pst_{\text{rchsed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \pm pst_{\text{dif}} \qquad \text{7:4.3.2}$$

where:

- $\Delta pst_{\text{rchwtr}}$ and $\Delta pst_{\text{rchsed}}$ are daily changes in pesticide mass in the water and sediment layers ($\text{mg pst}$).
- $pst_{\text{in}}$ is incoming pesticide mass transported into the reach segment ($\text{mg pst}$).
- $pst_{\text{sol,o}}$ and $pst_{\text{sorb,o}}$ are dissolved and particulate pesticide removed via outflow ($\text{mg pst}$).
- $pst_{\text{deg,wtr}}$ and $pst_{\text{deg,sed}}$ are water and sediment degradation losses ($\text{mg pst}$).
- $pst_{\text{vol,wtr}}$ is water-column volatilization loss ($\text{mg pst}$).
- $pst_{\text{stl,wtr}}$ and $pst_{\text{rsp,wtr}}$ are settling and resuspension exchanges ($\text{mg pst}$).
- $pst_{\text{dif}}$ is water-sediment dissolved diffusion transfer ($\text{mg pst}$).
- $pst_{\text{bur}}$ is permanent burial loss from active bed sediment ($\text{mg pst}$).

In SWAT+, water-column and benthic pesticide pools additionally receive daughter-metabolite formation from parent pesticide degradation, and total remaining water-layer pesticide is split between channel storage and downstream outflow regardless of soluble/sorbed partitioning.

### Source Code Implementation

**Classification: Extended implementation (`ch_rtpest` tracks mass sequentially in mg, zeroes trace totals below `1.e-12`, and adds metabolite production).**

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

Table: SWAT+ mass-balance state variables in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{in}}$ ($\text{mg}$) | `hcs1%pest(ipest)` | Incoming reach pesticide mass in `ch_rtpest` |
| Water & bed pools ($\text{mg}$) | `chpstmass`, `sedpstmass` -> `ch_water`, `ch_benthic` | Sequentially updated across processes in `ch_rtpest` |
| Trace pool floor | `1.e-12` mg | Zeroes reach pools, `hcs2%pest`, and `chpst%pest` diagnostics |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling* (two-compartment stream pesticide mass balance).
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.3 (Equations 7:4.3.1–7:4.3.2).

### Changes from SWAT 2009

SWAT+ sequentially modifies `chpstmass` and `sedpstmass` through each transformation step in `ch_rtpest` (so later fluxes see depleted pools), resets negligible channel totals (`< 1.e-12` mg) together with diagnostics, and routes parent-pesticide decay fractions into daughter metabolite pools.
