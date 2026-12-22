# Temperature Stress

Temperature stress reflects how far daily mean air temperature diverges from the crop's optimal temperature for growth. Growth stops at the base temperature and is unrestricted at the optimum. Between and above these points, SWAT+ describes the response with a sine curve:

$$
tstrs = 1 - \sin\!\left(1.5707\,\frac{\overline{T}_{\text{av}} - T_{\text{base}}}{T_{\text{opt}} - T_{\text{base}}}\right) \qquad \text{when } T_{\text{base}} < \overline{T}_{\text{av}} < 2\,T_{\text{opt}} - T_{\text{base}} \qquad \text{5:3.1.5}
$$

where:

- $tstrs$ is the temperature stress for a given day (dimensionless).
- $\overline{T}_{\text{av}}$ is the mean air temperature for the day ($^{\circ}\text{C}$).
- $T_{\text{base}}$ is the base temperature for growth of the plant ($^{\circ}\text{C}$).
- $T_{\text{opt}}$ is the optimal temperature for growth of the plant ($^{\circ}\text{C}$).

Stress is complete at or below the base temperature, and again at the same distance above the optimum. The curve is therefore symmetric about the optimal temperature.

Figure 5:3-1 shows the exponential response used in SWAT 2009, which has the same limits and optimum but a flatter top.

![Figure 5:3-1: Impact of mean air temperature on plant growth in SWAT 2009, for a base temperature of 0 C and an optimal temperature of 15 C](../../../../.gitbook/assets/ag1.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.1.5 Temperature stress | $tstrs = 1 - \sin\!\left(1.5707\,\frac{\overline{T}_{\text{av}} - T_{\text{base}}}{T_{\text{opt}} - T_{\text{base}}}\right) \qquad \text{when } T_{\text{base}} < \overline{T}_{\text{av}} < 2\,T_{\text{opt}} - T_{\text{base}}$ | **Replaces the SWAT 2009 curve in `pl_tstr`**; stored as its complement `strst` and limited to between `0.` and `1.` |

Both the legacy exponential stress calculation and the subsequent APEX sine overwrite execute in [`pl_tstr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_tstr.f90#L46-L77):

```fortran
      tgx = w%tave - pldb(idp)%t_base

      if (tgx <= 0.) then
        pcom(j)%plstr(ipl)%strst = 0.
      else
        if (w%tave > pldb(idp)%t_opt) then
         tgx = 2. * pldb(idp)%t_opt - pldb(idp)%t_base - w%tave
        end if

        rto = 0.
        rto = ((pldb(idp)%t_opt - w%tave) / (tgx + 1.e-6)) ** 2

        if (rto <= 200. .and. tgx > 0.) then
          pcom(j)%plstr(ipl)%strst = Exp(-0.1054 * rto)
        else
          pcom(j)%plstr(ipl)%strst = 0.
        end if

        if(w%tmin <= wgn_pms(iwgen)%tmp_an - 15.) pcom(j)%plstr(ipl)%strst = 0.

      end if

      !! APEX temperature stress equation
      rto = (w%tave - pldb(idp)%t_base) / (pldb(idp)%t_opt - pldb(idp)%t_base)
      if (rto > 0. .or. rto < 2.) then
        pcom(j)%plstr(ipl)%strst = Sin(1.5707 * rto)
      else
        pcom(j)%plstr(ipl)%strst = 0.
      end if

      pcom(j)%plstr(ipl)%strst = max (0., pcom(j)%plstr(ipl)%strst)
      pcom(j)%plstr(ipl)%strst = amin1 (1., pcom(j)%plstr(ipl)%strst)
```

By source reading, lines 69–77 completely overwrite the exponential values, including the check at line 64 that stopped growth on unusually cold days; moreover, `rto > 0. .or. rto < 2.` at line 70 is a tautology for all real `rto`, so the `else` branch at line 73 cannot be reached (clamped afterward to `[0, 1]` at lines 76–77, so the sine becomes positive again, and stress is relieved, when `rto` lies above 4 or below -2).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $T_{\text{opt}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_opt` | Optimal temperature in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $tstrs$ | `1. - pcom(j)%plstr(ipl)%strst` | Computed in `pl_tstr` |
| $\overline{T}_{\text{av}}$ ($^{\circ}\text{C}$) | `w%tave` | Daily mean air temperature |

### Changes from SWAT 2009

SWAT 2009 used an exponential curve about the optimal temperature (equations 5:3.1.2 to 5:3.1.5). Between the base and optimal temperatures it was

- $tstrs = 1 - \exp\left[-0.1054\,(T_{\text{opt}} - \overline{T}_{\text{av}})^2 / (\overline{T}_{\text{av}} - T_{\text{base}})^2\right]$,

with a mirrored form above the optimum and complete stress outside the range. `pl_tstr` still evaluates this curve but then overwrites the result with the sine curve from APEX, so the exponential form has no effect on growth.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.1.2, Eqs. 5:3.1.2–5:3.1.5 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
