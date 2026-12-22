# Overbank Flow and Floodplain Deposition

When daily inflow produces a flood peak large enough to spill onto the floodplain, SWAT+ traps a share of the incoming suspended sediment and particulate nutrients there before wetland diversion or downstream routing.

The water side of this exchange is calculated elsewhere. SWAT+ first [estimates the daily peak discharge](../water-routing/flow-rate-and-velocity.md) from the daily inflow and drainage area. The peak relative to an adjusted bankfull discharge then sets the [overbank flow fraction and overbank water volume](../water-routing/floodplain-exchange.md), $f_{\text{ob}}$ and $V_{\text{ob}}$. Floodplain deposition activates when $f_{\text{ob}} > 0.05$.

### Floodplain trap efficiency

Trap efficiency uses an exponential settling relation over an effective floodplain area. That area is a strip five channel widths wide along the full reach length:

$$
\eta_{\text{fp}} = 1 - \exp\!\left(-\frac{\ell_0 A_{\text{fp}}}{V_{\text{ob}}}\right) \qquad \text{7:2.1.1}
$$

where:

- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $\ell_0$ is an implicit daily settling distance ($1\,\text{m}$).
- $A_{\text{fp}}$ is effective floodplain area ($\text{m}^2$).
- $V_{\text{ob}}$ is daily overbank water volume ($\text{m}^3$).

### Deposited sediment and particulate nutrients

Floodplain sediment and particulate nutrient loads are proportional to the overbank fraction and trap efficiency:

$$
M_{\text{fp}} = \eta_{\text{fp}} f_{\text{ob}} M_{\text{in}} \qquad \text{7:2.1.2}
$$

where:

- $M_{\text{fp}}$ is sediment deposited on the floodplain (metric tons).
- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $M_{\text{in}}$ is incoming suspended sediment mass (metric tons).

$$
M_{\text{fp},j} = \eta_{\text{fp}} f_{\text{ob}} E_j M_{\text{in},j} \qquad \text{7:2.1.3}
$$

where:

- $M_{\text{fp},j}$ is deposited floodplain mass of constituent $j$ (organic nitrogen or sediment-bound phosphorus) ($\text{kg}$).
- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $E_j$ is the dimensionless deposition enrichment ratio for constituent $j$.
- $M_{\text{in},j}$ is incoming mass of constituent $j$ ($\text{kg}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:2.1.1 Floodplain trap efficiency | $\eta_{\text{fp}} = 1 - \exp\!\left(-\frac{\ell_0 A_{\text{fp}}}{V_{\text{ob}}}\right)$ | **SWAT+ addition**. Adapted from the Dynamic SedNet relation. It overwrites an earlier logarithmic estimate. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L141-L151) |
| 7:2.1.2 Sediment deposition | $M_{\text{fp}} = \eta_{\text{fp}} f_{\text{ob}} M_{\text{in}}$ | **SWAT+ addition**. Removed from the incoming load. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L153-L162) |
| 7:2.1.3 Particulate nutrient deposition | $M_{\text{fp},j} = \eta_{\text{fp}} f_{\text{ob}} E_j M_{\text{in},j}$ | **SWAT+ addition**. Applies to organic nitrogen and sediment-bound phosphorus. The nitrate and soluble phosphorus terms are zero. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L155-L162) |

**Floodplain trapping — adapted exponential.** Inside the overbank branch, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L141-L145) computes and clamps `0.05 * log(sd_ch(ich)%fp_inun_days) + 0.1` (without guarding nonpositive `fp_inun_days`), computes `fp_m2 = 5. * sd_ch(ich)%chw * sd_ch(ich)%chl * 1000.`, and immediately overwrites `trap_eff` before deducting deposited loads as shown in [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L151-L162):

```fortran
        trap_eff = 1. - exp (-fp_m2 / flovol_ob)   ! rcurv%vol_fp

        fp_dep%sed = trap_eff * fr_ob * ht1%sed   ! * trap_adj
        !! deposit Particulate P and N in the floodplain
        fp_dep%orgn = trap_eff * fr_ob * sd_ch(ich)%n_dep_enr * ht1%orgn
        fp_dep%sedp = trap_eff * fr_ob * sd_ch(ich)%p_dep_enr * ht1%sedp
        !! trap nitrate and sol P in flood plain - when not simulating flood plain interactions?
        fp_dep%no3 = 0.         !trap_eff * ht1%no3
        fp_dep%solp = 0.        !trap_eff * ht1%solp

        !! subtract flood plain deposition from channel outflow
        ht1 = ht1 - fp_dep
```

Connected wetlands can receive part of the remaining load before downstream routing; see [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md). Morphology reporting also records `fp_t` and `fp_mm` (assuming a bulk density of 1 metric ton per cubic meter) at [lines 302–304](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L302-L304).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Overbank fraction $f_{\text{ob}}$ and volume $V_{\text{ob}}$ | `fr_ob`, `flovol_ob` | Calculated ([Floodplain Exchange](../water-routing/floodplain-exchange.md)) |
| Effective floodplain area $A_{\text{fp}}$ and $\ell_0$ | `fp_m2`, implicit `1.` m | `5. * chw * chl * 1000.` from [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) and [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) |
| Trap efficiency $\eta_{\text{fp}}$ | `trap_eff` | Built-in exponential; overwrites preliminary log term using [fp_inun_days](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) |
| Incoming loads $M_{\text{in}}$, $M_{\text{in},j}$ | `ht1%sed`, `ht1%orgn`, `ht1%sedp` | Incoming sediment (metric tons) and organic N or sediment-bound P (kg) |
| Nutrient enrichment $E_j$ | `n_dep_enr`, `p_dep_enr` | [n_dep_enr](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) and [p_dep_enr](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) |
| Floodplain deposition $M_{\text{fp}}$, $M_{\text{fp},j}$ | `fp_dep%sed`, `fp_dep%orgn`, `fp_dep%sedp` | Removed from `ht1` (`fp_dep%no3 = 0.`, `fp_dep%solp = 0.`) |

### Changes from SWAT 2009

SWAT 2009 partitioned fine-sediment floodplain deposition by flow cross-sectional area. SWAT+ introduces the cubic overbank fraction and an exponential floodplain trap efficiency based on effective floodplain area and daily overbank water volume.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:2.2.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Ellis, R.J. 2018. _Dynamic SedNet Component Model Reference Guide: Update 2017_. Queensland Department of Environment and Science, Brisbane. [Reference guide](https://www.publications.qld.gov.au/dataset/dynamic-sednet-reference-guide/resource/99660005-afff-4b56-9639-6a9336332eec).
