# Transmission Losses

Transmission loss occurs when stream water infiltrates the bed and banks. It is especially important in ephemeral streams, where stormflow can cross dry, permeable alluvium. Intermittent and perennial streams can also lose water along reaches where the hydraulic gradient favors flow out of the channel. Coarse sand and clean gravel generally transmit water more readily than fine or consolidated bed material.

Table 7:1-4 gives example hydraulic conductivities for bed materials (after Lane, 1983).

| Bed material group | Bed material characteristics | Hydraulic conductivity |
| --- | --- | --- |
| 1, very high loss rate | Very clean gravel and large sand | > 127 mm/hr |
| 2, high loss rate | Clean sand and gravel, field conditions | 51–127 mm/hr |
| 3, moderately high loss rate | Sand and gravel mixture with low silt-clay content | 25–76 mm/hr |
| 4, moderate loss rate | Sand and gravel mixture with high silt-clay content | 6–25 mm/hr |
| 5, insignificant to low loss rate | Consolidated bed material; high silt-clay content | 0.025–2.5 mm/hr |

The daily reach calculation represents the infiltrating surface as a rectangle with the reach length and bankfull top width. The effective conductivity gives a depth of water lost per hour. Multiplying by a full day's duration and by this area gives the potential loss.

$$
V_{\text{pot}} = K_{\text{ch}} L W_{\text{bf}} \Delta t \qquad \text{7:1.5.1}
$$

where:

- $V_{\text{pot}}$ is the potential transmission loss over one day (m³).
- $K_{\text{ch}}$ is the effective hydraulic conductivity of the channel alluvium (mm/h).
- $L$ is the reach length (km).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $\Delta t$ is the daily contact duration (24 h).

The conversion from kilometers to meters cancels the conversion from millimeters to meters.

The loss cannot exceed the water left in the main channel after outflow has been routed. Seepage removes the same fraction of the water, suspended sediment, and dissolved mass held in the main channel. The lost water leaves the reach and does not return. [Evaporation](evaporation-losses.md) acts on the water that remains.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Potential loss | 7:1.5.1 | Changed from SWAT 2009 equation 7:1.5.1. Uses a full day and bankfull width instead of travel time and wetted perimeter. |

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L202) applies the loss after the routing loop and only when main-channel storage exceeds 1.e-6 m³. A preceding line based on the wetted perimeter is immediately overwritten by the bankfull-width line, so the perimeter never enters the result. The loss is capped at available storage, and the whole storage hydrograph (water, sediment and dissolved constituents) is scaled by the remaining fraction. With daily steps, a reach whose travel time is 12 hours or less can [release all its water](variable-storage-routing-method.md) under Variable Storage routing with the default multiplier, leaving nothing to lose.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L197-L201)

```fortran
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * sd_ch(jrch)%chw * 24.
        trans_loss = Min(trans_loss, ch_stor(jrch)%flo)
        !! subtract transmission loses from outflow
        rto = trans_loss / ch_stor(jrch)%flo
        ch_stor(jrch) = (1. - rto) * ch_stor(jrch)
```

The daily seepage output depends on the gridded groundwater switch. See known implementation issues below.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L203-L208)

```fortran
      !if gwflow active, seepage computed in gwflow routine
      if(bsn_cc%gwflow == 0) then
        ch_wat_d(ich)%seep = trans_loss
      else
        ch_wat_d(ich)%seep = 0.
      endif
```

When the [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) switch is `1`, [gridded groundwater exchange](aquifer-channel-linkage.md) is calculated separately, [before routing](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L146-L151).

The conductivity is [copied from the input](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L83) without a range check.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{\text{ch}}$ | `sd_ch(jrch)%chk` | [k](../../../introduction-1/channels/hyd-sed-lte.cha/k.md) in `hyd-sed-lte.cha` (mm/h) |
| $L$ | `sd_ch(jrch)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| $W_{\text{bf}}$ | `sd_ch(jrch)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) |
| $\Delta t$ | `24.` | Built-in constant (h) |
| $V_{\text{pot}}$ | `trans_loss` before the cap | Calculated (m³); the capped value is reported as `ch_wat_d(ich)%seep` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Loss is deducted even with gridded groundwater:** [`ch_rtmusk.f90#L194-L208`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L208) removes the conventional loss from storage before checking the gridded groundwater option, so storage can fall while reported seepage is zero (from source reading).
* **No range check on conductivity:** [`sd_hydsed_init.f90#L83`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L83) copies the input as entered, so a negative value would add water to the channel (from source reading).
* **No loss after a full release:** [`ch_rtmusk.f90#L194-L202`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L202) applies seepage only to water left in the channel after routing, so a reach that releases all its water in the step loses none (from source reading).

</details>

### Changes from SWAT 2009

- The potential loss uses a full day and the fixed bankfull width. SWAT 2009 used the flow travel time and the wetted perimeter (its equation 7:1.5.1).
- Lost water is removed from the reach. SWAT 2009 passed it to bank storage or the deep aquifer.

### Related literature

- Lane, L. J. (1982). Distributed model for small semi-arid watersheds. *Journal of Hydraulic Engineering* 108(HY10):1114–1131. [Report](https://www.tucson.ars.ag.gov/unit/publications/PDFfiles/383.pdf)
- Lane, L. J. (1983). Chapter 19: Transmission losses. In *National Engineering Handbook, Section 4: Hydrology*, pp. 19-1–19-21. U.S. Department of Agriculture, Soil Conservation Service.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.5, equation 7:1.5.1 and Table 7:1-4, p. 438. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=466)
