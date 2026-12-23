# Outflow

Dissolved and particulate pesticide remaining in the water layer after in-stream transformations is exported downstream in reach outflow according to the ratio of reach outflow volume ($Q$) to total reach outflow plus end-of-day water storage ($V$):

$$pst_{\text{sol,o}} = Q\,\frac{F_d\,pst_{\text{rchwtr}}}{V} \qquad \text{7:4.1.13}$$

$$pst_{\text{sorb,o}} = Q\,\frac{F_p\,pst_{\text{rchwtr}}}{V} \qquad \text{7:4.1.14}$$

where $pst_{\text{sol,o}}$ and $pst_{\text{sorb,o}}$ are dissolved and particulate pesticide removed via outflow ($\text{mg pst}$), $Q$ is daily reach outflow volume ($\text{m}^3$), $F_d$ and $F_p$ are dissolved and particulate pesticide fractions, $pst_{\text{rchwtr}}$ is water-layer pesticide mass ($\text{mg pst}$), and $V$ is total reach water volume ($\text{m}^3$).

In SWAT+, rather than exporting dissolved and sorbed outflow separately via Equations 7:4.1.13–7:4.1.14, total remaining water-layer pesticide is split between downstream outflow and retained channel storage according to the ratio of reach outflow volume to total reach outflow plus water storage.

### Source Code Implementation

**Classification: Simplified combined outflow (`ch_rtpest` exports total water-column pesticide `hcs2%pest = rto_out * chpstmass` rather than separate soluble/sorbed outflow variables).**

Downstream pesticide export `hcs2%pest` and retained channel water storage `ch_water%pest` are computed at the end of the pesticide loop in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L246-L250):

```fortran
        !! calculate outflow and storage in water column
        rto_out = ht2%flo / (1.e-6 + ht2%flo + ch_stor(jrch)%flo)
        rto_out = Min (1., rto_out)
        hcs2%pest(ipest) = rto_out * chpstmass
        ch_water(jrch)%pest(ipest) = (1. - rto_out) * chpstmass
```

Table 7:4-1: SWAT+ input variables that pertain to pesticide in the water layer.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{oc}$ (soil organic-carbon partitioning) | `pestdb(jpst)%koc` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` (scaled by `sd_ch%carbon / 100.`) |
| $t_{1/2,\text{aq}}$ (aqueous half-life, $\text{d}$) | `pestdb(jpst)%aq_hlife` | [aq\_hlife](../../../../introduction-1/databases/pesticide.pes/aq_hlife.md) in `pesticide.pes` |
| $v_v$ (volatilization velocity, $\text{m/d}$) | `pestdb(jpst)%aq_volat` | [aq\_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) in `pesticide.pes` |
| $v_s$ (settling velocity, $\text{m/d}$) | `pestdb(jpst)%aq_settle` | [aq\_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) in `pesticide.pes` |
| Outflow split fraction | `rto_out` | `ht2%flo / (1.e-6 + ht2%flo + ch_stor%flo)` capped at `1.` |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.1.5 (Equations 7:4.1.13–7:4.1.14).

### Changes from SWAT 2009

SWAT+ merges separate dissolved and particulate outflow terms (`7:4.1.13`–`7:4.1.14`) into one total-pesticide outflow fraction `rto_out = min(1., ht2%flo / (1.e-6 + ht2%flo + ch_stor%flo))` applied to `chpstmass`, storing the remainder `(1 - rto_out) * chpstmass` in `ch_water`.
