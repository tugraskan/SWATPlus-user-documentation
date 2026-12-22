# Volatilization

Dissolved pesticide in the stream water column can volatilize across the air-water interface. Daily volatilization loss scales the dissolved mass ($F_d\,pst_{\text{rchwtr}}$) by the volatilization mass-transfer velocity $v_v$ ($\text{m/day}$), flow depth $depth$ ($\text{m}$), and flow travel time $TT$ ($\text{days}$):

$$
pst_{\text{vol,wtr}} = \frac{v_v}{depth}\,F_d\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.6}
$$

where:

- $pst_{\text{vol,wtr}}$ is the pesticide mass removed by volatilization (kg).
- $v_v$ is the volatilization mass-transfer velocity (m/day).
- $depth$ is the flow depth (m).
- $F_d$ is the dissolved fraction of the pesticide in the water.
- $pst_{\text{rchwtr}}$ is the pesticide mass in the water layer (kg).
- $TT$ is the travel time through the reach (days).

The loss cannot exceed the dissolved mass in the water layer.

The transfer velocity combines the resistance of a liquid film and a gas film at the water surface (Whitman, 1923; Lewis and Whitman, 1924). Compounds with a high Henry's constant leave the water easily, and the liquid film controls their transfer. For compounds with a low Henry's constant, the gas film controls it. Turbulence renews both films and increases the transfer (Higbie, 1935; Danckwerts, 1951; O'Connor and Dobbins, 1958). SWAT+ takes the combined velocity as an input for each compound.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.1.6 Volatilization loss | $pst_{\text{vol,wtr}} = \frac{v_v}{depth}\,F_d\,pst_{\text{rchwtr}}\,TT$ | **Direct**. Limited to the dissolved mass that remains after degradation. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L143-L150) |
| Transfer velocity from film theory | Not an equation | **Not implemented**. The velocity is an input. |

Dissolved-phase volatilization loss (`volat`) and dissolved-mass capping execute after water-column degradation in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L143-L150):

```fortran
          !! calculate amount of pesticide that volatilizes from reach
          chpst%pest(ipest)%volat = pestdb(jpst)%aq_volat * frsol * chpstmass * tday / depth
          if (chpst%pest(ipest)%volat > frsol * chpstmass) then
            chpst%pest(ipest)%volat = frsol * chpstmass
            chpstmass = chpstmass - chpst%pest(ipest)%volat
          else
            chpstmass = chpstmass - chpst%pest(ipest)%volat
          end if
```

`chpstmass` already reflects prior aqueous degradation (`#L120-L141`) when `volat` is evaluated, and `depth` comes from `rcurv_interp_flo` in `sd_channel_control3`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Transfer velocity $v_v$ (m/day) | `pestdb(jpst)%aq_volat` | [aq\_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) in `pesticide.pes` |
| Volatilized mass $pst_{\text{vol,wtr}}$ (kg) | `chpst%pest(ipest)%volat` | Calculated |
| Dissolved fraction $F_d$ | `frsol` | [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| Water-layer mass $pst_{\text{rchwtr}}$ (kg) | `chpstmass` | Current value after the preceding processes |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Flow depth $depth$ (m) | `depth` | Rating curve, at least 0.01 m |

### Changes from SWAT 2009

SWAT+ keeps the volatilization equation and reads the transfer velocity for each compound. SWAT 2009 read it for each reach and gave film-theory equations for estimating it (equations 7:4.1.9 to 7:4.1.11).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.1.3, Eq. 7:4.1.8–7:4.1.11 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Whitman, W.G. 1923. The two-film theory of gas adsorption. Chem. Metallurg. Eng. 29:146-148.
- Lewis, W.K. and W.G. Whitman. 1924. Principles of gas absorption. Ind. Eng. Chem. 16:1215-1220.
- Higbie, R. 1935. The rate of adsorption of a pure gas into a still liquid during short periods of exposure. Trans. Amer. Inst. Chem. Engin. 31:365-389.
- Danckwerts, P.V. 1951. Significance of liquid-film coefficients in gas absorption. Ind. Eng. Chem. 43:1460-1467.
- O’Connor, D.J. and W.E. Dobbins. 1958. Mechanism of reaeration in natural streams. Trans. ASCE. 123:641-684.
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
