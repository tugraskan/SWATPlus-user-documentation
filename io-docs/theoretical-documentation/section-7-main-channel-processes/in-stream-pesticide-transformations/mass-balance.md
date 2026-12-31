# Mass Balance

The processes that act on a pesticide in a channel combine into one daily mass balance for the water layer and one for the active sediment layer:

$$\Delta pst_{\text{rchwtr}} = pst_{\text{in}} - \left(pst_{\text{sol,o}} + pst_{\text{sorb,o}}\right) - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}} \qquad \text{7:4.3.1}$$

where:

- $\Delta pst_{\text{rchwtr}}$ is the change in pesticide mass in the water layer (mg).
- $pst_{\text{in}}$ is the pesticide added by inflow (mg).
- $pst_{\text{sol,o}}$ is the dissolved pesticide leaving in the outflow (mg).
- $pst_{\text{sorb,o}}$ is the particulate pesticide leaving in the outflow (mg).
- $pst_{\text{deg,wtr}}$ is the pesticide degraded in the water (mg).
- $pst_{\text{vol,wtr}}$ is the pesticide lost by volatilization (mg).
- $pst_{\text{stl,wtr}}$ is the pesticide removed by settling (mg).
- $pst_{\text{rsp,wtr}}$ is the pesticide added by resuspension (mg).
- $pst_{\text{dif}}$ is the pesticide exchanged by diffusion (mg), added when it moves into the water and subtracted when it moves into the sediment.

$$\Delta pst_{\text{rchsed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \pm pst_{\text{dif}} \qquad \text{7:4.3.2}$$

where:

- $\Delta pst_{\text{rchsed}}$ is the change in pesticide mass in the sediment layer (mg).
- $pst_{\text{deg,sed}}$ is the pesticide degraded in the sediment (mg).
- $pst_{\text{stl,wtr}}$ is the pesticide added by settling (mg).
- $pst_{\text{rsp,wtr}}$ is the pesticide removed by resuspension (mg).
- $pst_{\text{bur}}$ is the pesticide removed by burial (mg).
- $pst_{\text{dif}}$ is the pesticide exchanged by diffusion (mg), added when it moves into the sediment and subtracted when it moves into the water.

Each term is described on its own page under [Pesticide in the Water](pesticide-in-the-water/README.md) and [Pesticide in the Sediment](pesticide-in-the-sediment/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Water layer balance | 7:4.3.1 | Transformed. Daughter formation is added, and dissolved pesticide above the solubility limit moves to the sediment. |
| Sediment layer balance | 7:4.3.2 | Transformed. Daughter formation and the solubility transfer are added. |

SWAT+ does not evaluate the two equations as single sums. It updates the water and sediment masses one process at a time, so each process acts on what the earlier ones left. The order is water degradation, volatilization, settling, resuspension, diffusion, burial, the solubility limit, sediment degradation, and outflow.

Each pesticide starts from the incoming load and the two stored amounts:

[ch_rtpest.f90#L72-L78](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L72-L78)

```fortran
        pstin = hcs1%pest(ipest)

        !! calculate mass of pesticide in reach
        chpstmass = pstin + ch_water(jrch)%pest(ipest)

        !! calculate mass of pesticide in bed sediment
        sedpstmass = ch_benthic(jrch)%pest(ipest)
```

If the two together are below 10⁻¹², both are set to zero and the pesticide is [skipped](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L80-L89). After burial, dissolved pesticide above the solubility limit moves to the sediment:

[ch_rtpest.f90#L202-L206](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L202-L206)

```fortran
          solmax = pestdb(jpst)%solub * wtrin
          if (solmax < chpstmass * frsol) then
            sedpstmass = sedpstmass + (chpstmass * frsol - solmax)
            chpstmass = chpstmass - (chpstmass * frsol - solmax)
          end if
```

After sediment degradation, the two amounts are stored before the [outflow split](pesticide-in-the-water/outflow.md):

[ch_rtpest.f90#L239-L244](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L239-L244)

```fortran
        if (wtrin > 1.e-6) then
          hcs1%pest(ipest) = chpstmass
        else
          sedpstmass = sedpstmass + chpstmass
        end if
        ch_benthic(jrch)%pest(ipest) = sedpstmass
```

The routine runs only on [days with channel inflow](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L193), so the stored amounts do not change on other days.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{in}}$ | `pstin` | Incoming channel load |
| $\Delta pst_{\text{rchwtr}}$ | `chpstmass`, `ch_water` | Water mass updated process by process, then stored |
| $\Delta pst_{\text{rchsed}}$ | `sedpstmass`, `ch_benthic` | Sediment mass updated process by process, then stored |
| $pst_{\text{sol,o}}$, $pst_{\text{sorb,o}}$ | `hcs2%pest` | [Outflow](pesticide-in-the-water/outflow.md) |
| $pst_{\text{deg,wtr}}$, $pst_{\text{deg,sed}}$ | `react`, `react_bot` | [Water](pesticide-in-the-water/degradation.md) and [sediment](pesticide-in-the-sediment/degradation.md) degradation |
| $pst_{\text{vol,wtr}}$ | `volat` | [Volatilization](pesticide-in-the-water/volatilization.md) |
| $pst_{\text{stl,wtr}}$ | `settle` | [Settling](pesticide-in-the-water/settling.md) |
| $pst_{\text{rsp,wtr}}$ | `resus` | [Resuspension](pesticide-in-the-sediment/resuspension.md) |
| $pst_{\text{dif}}$ | `difus` | [Diffusion](pesticide-in-the-sediment/diffusion.md) |
| $pst_{\text{bur}}$ | `bury` | [Burial](pesticide-in-the-sediment/burial.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Solubility limit is 1000 times too high:** [`ch_rtpest.f90#L202-L206`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L202-L206) compares the solubility times the water volume, in grams, with a pesticide mass in kilograms (from source reading).
* **Starting sediment stores use the wrong record:** [`sd_hydsed_init.f90#L265`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L265) takes the active depth for every pesticide from the record numbered like the starting record (confirmed by run).

</details>

### Changes from SWAT 2009

- The balance is kept for every listed pesticide, not one.
- Daughter compound formation and a solubility limit are added.

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.3, equations 7:4.3.1–7:4.3.2, pp. 501–502. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=529)
