# Volatilization

Dissolved pesticide in the stream water column can volatilize across the air-water interface. Daily volatilization loss scales the dissolved mass ($F_d\,pst_{\text{rchwtr}}$) by the volatilization mass-transfer velocity $v_v$ ($\text{m/day}$), flow depth $depth$ ($\text{m}$), and flow travel time $TT$ ($\text{days}$):

$$pst_{\text{vol,wtr}} = \frac{v_v}{depth}\,F_d\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.8}$$

Using Whitman's two-film resistance theory (Whitman, 1923; Lewis and Whitman, 1924; Chapra, 1997), $v_v$ depends on liquid-film and gas-film transfer velocities ($K_l$, $K_g$, in $\text{m/day}$), Henry's constant $H_e$ ($\text{atm}\cdot\text{m}^3/\text{mol}$), universal gas constant $R$ ($8.206 \times 10^{-5}\,\text{atm}\cdot\text{m}^3/(\text{K}\cdot\text{mol})$), and absolute temperature $T_K$ ($\text{K}$):

$$v_v = K_l\,\frac{H_e}{H_e + R\,T_K\,\left(K_l / K_g\right)} \qquad \text{7:4.1.9}$$

In surface-renewal theory (Higbie, 1935; Danckwerts, 1951; O'Connor and Dobbins, 1958; Chapra, 1997), phase transfer velocities depend on molecular diffusivities ($D_l$, $D_g$, in $\text{m}^2/\text{day}$) and surface renewal rates ($r_l$, $r_g$, in $1/\text{day}$), with liquid renewal proportional to velocity $v_c$ ($\text{m/s}$) over depth:

$$K_l = \sqrt{r_l\,D_l}, \qquad K_g = \sqrt{r_g\,D_g} \qquad \text{7:4.1.10}$$

$$r_l = \frac{86400\,v_c}{depth} \qquad \text{7:4.1.11}$$

In SWAT+, Equations 7:4.1.9–7:4.1.11 are **not computed** at runtime: users supply $v_v$ directly per pesticide in the pesticide database, and daily volatilization (Equation 7:4.1.8) is capped at the available dissolved mass ($F_d\,pst_{\text{rchwtr}}$).

### Source Code Implementation

**Classification: Direct Equation 7:4.1.8 (`ch_rtpest` reads `aq_volat` from `pesticide.pes`; two-film Equations `7:4.1.9`–`7:4.1.11` are user-prescribed).**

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

Notice `chpstmass` already reflects prior aqueous degradation (`#L120-L141`) when `volat` is evaluated, and `depth` comes from `rcurv_interp_flo` in `sd_channel_control3`.

Table: SWAT+ volatilization inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $v_v$ ($\text{m/day}$) | `pestdb(jpst)%aq_volat` | Aqueous volatilization coefficient in [aq\_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) (`pesticide.pes`) |
| $F_d$, $TT$ | `frsol`, `tday` | Dissolved fraction and travel duration ($\text{days}$) in `ch_rtpest` |
| $depth$ ($\text{m}$) | `depth` | Channel flow depth from `rcurv_interp_flo` |

### Related literature

- Whitman, W.G. (1923); Lewis, W.K. and W.G. Whitman (1924) (two-film transfer model, Equation 7:4.1.9).
- Higbie, R. (1935); Danckwerts, P.V. (1951); O'Connor, D.J. and W.E. Dobbins (1958) (surface renewal theory, Equations 7:4.1.10–7:4.1.11).
- Chapra, S.C. (1997), *Surface Water-Quality Modeling*; Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.1.3 (Equations 7:4.1.8–7:4.1.11).

### Changes from SWAT 2009

SWAT+ reads the volatilization velocity $v_v$ per compound from `pesticide.pes` (`aq_volat`) rather than a per-reach `.swq` input (`chpst_vol`) and caps volatilization at post-degradation dissolved mass `frsol * chpstmass`.
