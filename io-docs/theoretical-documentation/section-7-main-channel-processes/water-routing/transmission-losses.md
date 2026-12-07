# Transmission Losses

Many ephemeral and semi-arid stream channels lose water continuously by infiltration through the channel bed and banks into unsaturated alluvium or deeper groundwater (Lane, 1982, 1983).

![](../../../.gitbook/assets/a2.jpg)

Daily transmission seepage loss $V_{\text{tloss}}$ scales with effective bed hydraulic conductivity, active infiltrating channel surface area, and daily contact duration, bounded by the water volume stored in the main channel:

$$V_{\text{tloss}} = \min\left(V_{\text{ch}}, \; K_{\text{ch}} \, L \, W_{\text{ch}} \, \Delta t_{\text{day}}\right)$$

where:
- $V_{\text{tloss}}$ is transmission seepage loss ($\text{m}^3/\text{d}$)
- $V_{\text{ch}}$ is post-routing water volume remaining in main-channel storage ($\text{m}^3$)
- $K_{\text{ch}}$ is effective hydraulic conductivity of the channel alluvium ($\text{mm/hr}$)
- $L$ is reach length ($\text{km}$)
- $W_{\text{ch}}$ is channel top width ($\text{m}$)
- $\Delta t_{\text{day}} = 24\text{ hr}$ (unit conversion: $1\text{ mm} \times 1\text{ km} \times 1\text{ m} = 1\text{ m}^3$)

Dissolved constituents and suspended sediment in main-channel storage are removed proportionally with the fractional seepage volume $V_{\text{tloss}} / V_{\text{ch}}$.

### Source Code Implementation

In [`ch_rtmusk.f90#L194-L214`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L214), transmission losses are deducted from `ch_stor` after outflow routing whenever `ch_stor%flo > 1.e-6`. Note two critical behaviors in `43ce5456`:
1. **Wetted perimeter overwrite:** Line 196 computes seepage using `rcurv%wet_perim`, and line 197 immediately **overwrites** it with `trans_loss = sd_ch(ich)%chk * sd_ch(ich)%chl * sd_ch(ich)%chw * 24.`. Consequently, wetted perimeter and flow stage do not affect channel transmission losses; only fixed top width `chw`, length `chl`, and conductivity `chk` are used.
2. **Zeroed seepage budget output under `gwflow`:** When `bsn_cc%gwflow /= 0`, lines 204–208 set `ch_wat_d(ich)%seep = 0.`, even though `trans_loss` was already deducted from `ch_stor` on line 201.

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

      !! calculate evaporation losses
      if (ch_stor(jrch)%flo > 1.e-6) then
        !! calculate width of channel at water level - flood plain evap calculated in wetlands
        !if (dep_flo <= sd_ch(jrch)%chd) then
        !  topw = ch_rcurv(jrch)%out2%surf_area
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`k`](../../../introduction-1/channels/hyd-sed-lte.cha/k.md) | Effective bed hydraulic conductivity $K_{\text{ch}}$ ($\text{mm/hr}$) scaling `trans_loss` |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ ($\text{km}$) scaling infiltration surface area |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width $W_{\text{ch}}$ ($\text{m}$) used on line 197 (overwriting `wet_perim`) |
| [`gwflow`](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | When nonzero, suppresses reporting `ch_wat_d(ich)%seep` while still deducting `trans_loss` |
