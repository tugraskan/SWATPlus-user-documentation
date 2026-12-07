# Transmission Losses

Transmission loss occurs when stream water infiltrates the bed and banks. It is especially important in ephemeral streams, where stormflow can cross dry, permeable alluvium. Intermittent and perennial streams can also lose water along reaches where the hydraulic gradient favors flow out of the channel. Coarse sand and clean gravel generally transmit water more readily than fine or consolidated bed material.

![Example hydraulic conductivities for channel bed materials](../../../.gitbook/assets/a2.jpg)

The daily reach calculation represents the infiltrating surface as a rectangle with the reach length and bankfull top width. The effective conductivity gives a depth of water lost per hour. Multiplying by a full day's duration and by the representative area gives the potential loss.

$$
V_{\text{pot}} = K_{\text{ch}} L W_{\text{bf}} \Delta t
$$

where:

- $V_{\text{pot}}$ is the potential transmission loss over one day ($\text{m}^3$).
- $K_{\text{ch}}$ is the effective hydraulic conductivity of the channel alluvium ($\text{mm h}^{-1}$).
- $L$ is the reach length ($\text{km}$).
- $W_{\text{bf}}$ is the bankfull top width ($\text{m}$).
- $\Delta t$ is the daily contact duration ($24\text{ h}$).

The length conversion from kilometres to metres cancels the infiltration-depth conversion from millimetres to metres. Available water then limits the actual loss.

$$
V_{\text{seep}} = \min(V_{\text{avail}}, V_{\text{pot}})
$$

where $V_{\text{seep}}$ is the actual transmission loss over one day ($\text{m}^3$), $V_{\text{avail}}$ is the water remaining in the main channel after outflow routing ($\text{m}^3$), and $V_{\text{pot}}$ is the potential daily loss ($\text{m}^3$).

The cap lets the channel empty before the full potential loss is met. In the reach calculation, seepage reduces suspended sediment and the dissolved mass carried in the channel storage mixture by the same fraction as water. [Evaporation](evaporation-losses.md) acts on the water that remains.

### Source Code Implementation

After the routing loop, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L192-L208) evaluates the storage deduction only when `ch_stor(jrch)%flo > 1.e-6` m³. Line 197 immediately overwrites the estimate based on `rcurv%wet_perim` with one based on `sd_ch(jrch)%chw`. The loss is capped at available storage and the routine scales the entire `ch_stor(jrch)` hydrograph. The scalar multiplier scales sediment and dissolved fields such as nitrate and soluble phosphorus along with water. [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1440-L1465)

```fortran
      if (ch_stor(jrch)%flo > 1.e-6) then
        !! mm/hr * km * m * 24. = m3
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * rcurv%wet_perim * 24.
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * sd_ch(jrch)%chw * 24.
        trans_loss = Min(trans_loss, ch_stor(jrch)%flo)
        !! subtract transmission loses from outflow
        rto = trans_loss / ch_stor(jrch)%flo
        ch_stor(jrch) = (1. - rto) * ch_stor(jrch)
      end if
      !if gwflow active, seepage computed in gwflow routine
      if(bsn_cc%gwflow == 0) then
        ch_wat_d(ich)%seep = trans_loss
      else
        ch_wat_d(ich)%seep = 0.
      endif
```

When `bsn_cc%gwflow == 1`, the controller calls the separate channel–groundwater exchange routine before routing. The conventional storage deduction in the excerpt still occurs, while any nonzero `bsn_cc%gwflow` sets `ch_wat_d(ich)%seep` to zero. The channel–floodplain balance retains the deduction in `ch_fp_wb(jrch)%tl`. [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L145-L170) · [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L229-L243)

Channel initialization copies the three reach properties below into `sd_ch`. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83)

| Input | How SWAT+ uses it |
| --- | --- |
| [`k`](../../../introduction-1/channels/hyd-sed-lte.cha/k.md) | Effective alluvium conductivity $K_{\text{ch}}$ ($\text{mm h}^{-1}$), stored in `sd_ch(jrch)%chk`. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ ($\text{km}$), stored in `sd_ch(jrch)%chl`. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width $W_{\text{bf}}$ ($\text{m}$), stored in `sd_ch(jrch)%chw` and used in the final loss calculation. |
| [`gwflow`](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | A nonzero value zeros `ch_wat_d(ich)%seep` after the conventional storage deduction. A value of `1` enables the separate exchange calls. |

### Changes from SWAT 2009

The SWAT 2009 theory used flow travel time and the wetted perimeter, which measures contact with the bed and submerged banks. [Neitsch et al. (2011), §7:1.5](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=466)

$$
V_{\text{2009}} = K_{\text{ch}} T P_{\text{ch}} L \qquad \text{7:1.5.1}
$$

where:

- $V_{\text{2009}}$ is the SWAT 2009 transmission loss ($\text{m}^3$).
- $K_{\text{ch}}$ is the effective hydraulic conductivity of the channel alluvium ($\text{mm h}^{-1}$).
- $T$ is flow travel time ($\text{h}$).
- $P_{\text{ch}}$ is the wetted perimeter ($\text{m}$).
- $L$ is reach length ($\text{km}$).

The SWAT+ potential loss uses a full day and the fixed bankfull width. Flow conditions still affect how much water remains available for the deduction at the end of routing.

### Related literature

- Lane (1982) describes how infiltration in ephemeral alluvial channels affects water yield in small semiarid watersheds. [Distributed Model for Small Semiarid Watersheds](https://www.tucson.ars.ag.gov/unit/publications/PDFfiles/383.pdf)
- Lane (1983), chapter 19 of the Soil Conservation Service National Engineering Handbook, provides procedures for estimating transmission losses and is the source of the bed-material conductivity examples shown above. [References](../../references.md)
