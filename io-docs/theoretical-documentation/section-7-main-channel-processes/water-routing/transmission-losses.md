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

The daily reach calculation represents the infiltrating surface as a rectangle with the reach length and bankfull top width. The effective conductivity gives a depth of water lost per hour. Multiplying by a full day's duration and by the representative area gives the potential loss.

$$
V_{\text{pot}} = K_{\text{ch}} L W_{\text{bf}} \Delta t \qquad \text{7:1.5.1}
$$

where:

- $V_{\text{pot}}$ is the potential transmission loss over one day ($\text{m}^3$).
- $K_{\text{ch}}$ is the effective hydraulic conductivity of the channel alluvium ($\text{mm h}^{-1}$).
- $L$ is the reach length ($\text{km}$).
- $W_{\text{bf}}$ is the bankfull top width ($\text{m}$).
- $\Delta t$ is the daily contact duration ($24\text{ h}$).

The length conversion from kilometers to meters cancels the infiltration-depth conversion from millimeters to meters. Available water then limits the actual loss.

$$
V_{\text{seep}} = \min(V_{\text{avail}}, V_{\text{pot}}) \qquad \text{7:1.5.2}
$$

where:

- $V_{\text{seep}}$ is the actual transmission loss over one day ($\text{m}^3$).
- $V_{\text{avail}}$ is the water remaining in the main channel after outflow routing ($\text{m}^3$).
- $V_{\text{pot}}$ is the potential transmission loss over one day ($\text{m}^3$).

The cap lets the channel empty before the full potential loss is met. Seepage removes the same fraction of the water, suspended sediment and dissolved mass held in the main channel. [Evaporation](evaporation-losses.md) acts on the water that remains.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.5.1 Potential loss | $V_{\text{pot}} = K_{\text{ch}} L W_{\text{bf}} \Delta t$ | **Modified**. Uses a full day and the bankfull width. A preceding line based on the wetted perimeter is overwritten. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L197-L198) |
| 7:1.5.2 Loss limited by available water | $V_{\text{seep}} = \min(V_{\text{avail}}, V_{\text{pot}})$ | **Direct**. Applied to main-channel storage above $10^{-6}\ \text{m}^3$. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L201) |
| Gridded groundwater switch | Not an equation | **SWAT+ addition**. The switch affects reporting only. The storage deduction still happens, but the reported seepage is zero. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L203-L208) |

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L202) applies the loss after the routing loop and only when main-channel storage exceeds 1.e-6 m³. A preceding line based on the wetted perimeter is immediately overwritten by the bankfull-width line, so the perimeter never enters the result. The loss is capped at available storage, and the whole storage hydrograph (water, sediment and dissolved constituents) is scaled by the remaining fraction.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L197-L201)

```fortran
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * sd_ch(jrch)%chw * 24.
        trans_loss = Min(trans_loss, ch_stor(jrch)%flo)
        !! subtract transmission loses from outflow
        rto = trans_loss / ch_stor(jrch)%flo
        ch_stor(jrch) = (1. - rto) * ch_stor(jrch)
```

The daily seepage output depends on the gridded groundwater switch. The storage deduction above is unaffected by it, and the loss is still carried into the channel–floodplain balance.

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L203-L208)

```fortran
      !if gwflow active, seepage computed in gwflow routine
      if(bsn_cc%gwflow == 0) then
        ch_wat_d(ich)%seep = trans_loss
      else
        ch_wat_d(ich)%seep = 0.
      endif
```

When the switch equals 1, the channel controller calls the separate groundwater exchange routines before routing.

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L146-L151)

```fortran
      if(bsn_cc%gwflow.eq.1) then
        call gwflow_channel_exch(ich) !channel <--> groundwater
        call gwflow_canal(ich) !channel --> canal seepage
        call gwflow_tile(ich) !groundwater --> channel
        call gwflow_satexcess(ich) !groundwater --> channel
      end if
```

Channel initialization copies the reach properties from the channel input into the working reach record.

[sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L76-L83)

```fortran
        sd_ch(i)%chw = sd_chd(idb)%chw
        sd_ch(i)%chd = sd_chd(idb)%chd
        sd_ch(i)%chs = sd_chd(idb)%chs
        if (sd_ch(i)%chs < 1.e-9) sd_ch(i)%chs = .000001
        sd_ch(i)%chl = sd_chd(idb)%chl
        sd_ch(i)%chn = sd_chd(idb)%chn
        if (sd_ch(i)%chn < .01) sd_ch(i)%chn = .01
        sd_ch(i)%chk = sd_chd(idb)%chk
```

The routine has no check that the conductivity is positive, so a zero value gives no loss and a negative value would add water to the channel through a negative loss.

Inputs and state used on this page:

- Gridded groundwater switch: `bsn_cc%gwflow`. [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md); a nonzero value zeroes the reported seepage

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Conductivity $K_{\text{ch}}$ | `sd_ch(jrch)%chk` | [k](../../../introduction-1/channels/hyd-sed-lte.cha/k.md) (mm/hr) |
| Reach length $L$ | `sd_ch(jrch)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| Bankfull top width $W_{\text{bf}}$ | `sd_ch(jrch)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) |
| Contact duration $\Delta t$ | `24.` | Built-in constant (h) |
| Available water $V_{\text{avail}}$ | `ch_stor(jrch)%flo` | Main-channel storage after routing (m³) |
| Potential loss $V_{\text{pot}}$ | `trans_loss` before `Min` | Calculated (m³) |
| Actual loss $V_{\text{seep}}$ | `trans_loss` after `Min` | Calculated (m³); reported as `ch_wat_d(ich)%seep` |

### Changes from SWAT 2009

SWAT 2009 multiplied the conductivity by the flow travel time, the wetted perimeter, and the reach length (equation 7:1.5.1). The wetted perimeter measures contact with the bed and submerged banks. The SWAT+ potential loss uses a full day and the fixed bankfull width. Flow conditions still affect how much water remains available for the deduction at the end of routing.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:1.5, Eq. 7:1.5.1 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Lane, L.J. 1982. Distributed model for small semi-arid watersheds. J. Hydraulic Eng., ASCE, 108(HY10):1114-1131.
- Lane, L.J. 1983. Chapter 19: Transmission Losses. p.19-1–19-21. _In_ Soil Conservation Service. National engineering handbook, section 4: hydrology. U.S. Government Printing Office, Washington, D.C.
