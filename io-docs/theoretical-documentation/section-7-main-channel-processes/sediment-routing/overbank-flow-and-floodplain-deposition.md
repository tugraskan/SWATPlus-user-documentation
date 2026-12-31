# Overbank Flow and Floodplain Deposition

When daily inflow produces a flood peak large enough to spill onto the floodplain, SWAT+ traps a share of the incoming suspended sediment and particulate nutrients there before wetland diversion or downstream routing.

The water side of this exchange is calculated elsewhere. SWAT+ first [estimates the daily peak discharge](../water-routing/flow-rate-and-velocity.md) from the daily inflow and drainage area. The peak relative to an adjusted bankfull discharge then sets the [overbank flow fraction and overbank water volume](../water-routing/floodplain-exchange.md), $f_{\text{ob}}$ and $V_{\text{ob}}$. Floodplain deposition activates when $f_{\text{ob}} > 0.05$.

### Floodplain trap efficiency

Trap efficiency uses an exponential settling relation over an effective floodplain area equal to five channel widths along the full reach length ($A_{\text{fp}} = 5 W_{\text{bf}} L$):

$$
\eta_{\text{fp}} = 1 - \exp\!\left(-\frac{\ell_0 A_{\text{fp}}}{V_{\text{ob}}}\right) \qquad \text{7:2.2.1}
$$

where:

- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $\ell_0$ is an implicit daily settling distance (1 m).
- $A_{\text{fp}}$ is effective floodplain area (m²).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $L$ is the reach length (m).
- $V_{\text{ob}}$ is daily overbank water volume (m³).

### Deposited sediment and particulate nutrients

Floodplain sediment and particulate nutrient loads are proportional to the overbank fraction and trap efficiency:

$$
M_{\text{fp}} = \eta_{\text{fp}} f_{\text{ob}} M_{\text{in}} \qquad \text{7:2.2.2}
$$

where:

- $M_{\text{fp}}$ is sediment deposited on the floodplain (t).
- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $M_{\text{in}}$ is incoming suspended sediment mass (t).

$$
M_{\text{fp},j} = \eta_{\text{fp}} f_{\text{ob}} E_j M_{\text{in},j} \qquad \text{7:2.2.3}
$$

where:

- $M_{\text{fp},j}$ is deposited floodplain mass of constituent $j$ (organic nitrogen or sediment-bound phosphorus) (kg).
- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $E_j$ is the dimensionless deposition enrichment ratio for constituent $j$.
- $M_{\text{in},j}$ is incoming mass of constituent $j$ (kg).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Floodplain trap efficiency | 7:2.2.1 | Direct. It replaces an earlier estimate in the same block. |
| Sediment and nutrient deposition | 7:2.2.2, 7:2.2.3 | Direct, with nitrate and soluble phosphorus set to zero. |

**Floodplain trapping — adapted exponential.** Inside the overbank branch, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L141-L145) computes and limits `0.05 * log(sd_ch(ich)%fp_inun_days) + 0.1`, computes `fp_m2 = 5. * sd_ch(ich)%chw * sd_ch(ich)%chl * 1000.`, and immediately overwrites `trap_eff` before deducting deposited loads as shown in [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L151-L162):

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

Connected wetlands can receive part of the remaining load before downstream routing; see [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md). Morphology reporting also records `fp_t` and `fp_mm` (assuming a bulk density of 1 t/m³) at [lines 302–304](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L302-L304).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_{\text{ob}}$, $V_{\text{ob}}$ | `fr_ob`, `flovol_ob` | Calculated ([Floodplain Exchange](../water-routing/floodplain-exchange.md)) |
| $A_{\text{fp}}$ | `fp_m2` | `5. * chw * chl * 1000.` |
| $W_{\text{bf}}$, $L$ | `sd_ch(ich)%chw`, `sd_ch(ich)%chl` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) and [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) in `hyd-sed-lte.cha` |
| $\ell_0$ | Implicit `1.` | Built-in (m) |
| $\eta_{\text{fp}}$ | `trap_eff` | Calculated |
| $M_{\text{in}}$, $M_{\text{in},j}$ | `ht1%sed`, `ht1%orgn`, `ht1%sedp` | Incoming sediment (t) and organic nitrogen or sediment-bound phosphorus (kg) |
| $E_j$ | `n_dep_enr`, `p_dep_enr` | [n_dep_enr](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) and [p_dep_enr](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) in `sed_nut.cha` |
| $M_{\text{fp}}$, $M_{\text{fp},j}$ | `fp_dep%sed`, `fp_dep%orgn`, `fp_dep%sedp` | Removed from `ht1` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Inundation days have no effect:** [`sd_channel_sediment3.f90#L141-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L141-L162) overwrites the trap efficiency calculated from [fp_inun_days](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md), after taking its logarithm without checking for a value of zero or less (from source reading).
* **Deposition has no upper limit:** The product of trap efficiency, overbank fraction, and enrichment ratio is not capped, so a large ratio can remove more organic nitrogen or phosphorus than arrived ([`sd_channel_sediment3.f90#L151-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L151-L162)) (from source reading).

</details>

### Changes from SWAT 2009

- Trapping depends on the floodplain area and the daily overbank volume. The SWAT 2009 physically based option split deposition between floodplain and channel by their flow cross-sectional areas.
- Only the overbank share of the incoming load is subject to trapping.
- Organic nitrogen and sediment-bound phosphorus are deposited along with sediment.

### Related literature

- Ellis, R. J. (2018). *Dynamic SedNet Component Model Reference Guide: Update 2017*. Queensland Department of Environment and Science, Section 5.1.2, p. 22. This floodplain trapping relation is adapted here with the daily overbank volume and a 1 m settling distance. The guide's default settling velocity of 0.0007 m/s is about 60 m per day, so SWAT+ traps less for the same area and volume. [Reference guide](https://www.publications.qld.gov.au/ckan-publications-attachments-prod/resources/99660005-afff-4b56-9639-6a9336332eec/dynamicsednet_referenceguide_2017.pdf#page=26)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:2.2, p. 458. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=486)
