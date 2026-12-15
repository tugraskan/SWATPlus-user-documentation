# Temperature Stress

Temperature stress reflects how far daily mean air temperature diverges from the crop's optimal temperature for growth. In the legacy SWAT 2009 formulation (Neitsch et al., 2011), symmetric temperature stress is computed around $T_{\text{opt}}$ between $T_{\text{base}}$ and $2\,T_{\text{opt}} - T_{\text{base}}$:

$$tstrs = 1 \qquad \text{when } \overline{T}_{\text{av}} \le T_{\text{base}} \qquad \text{5:3.1.2}$$

$$tstrs = 1 - \exp\!\left[\frac{-0.1054\,\left(T_{\text{opt}} - \overline{T}_{\text{av}}\right)^2}{\left(\overline{T}_{\text{av}} - T_{\text{base}}\right)^2}\right] \qquad \text{when } T_{\text{base}} < \overline{T}_{\text{av}} \le T_{\text{opt}} \qquad \text{5:3.1.3}$$

$$tstrs = 1 - \exp\!\left[\frac{-0.1054\,\left(T_{\text{opt}} - \overline{T}_{\text{av}}\right)^2}{\left(2\,T_{\text{opt}} - \overline{T}_{\text{av}} - T_{\text{base}}\right)^2}\right] \qquad \text{when } T_{\text{opt}} < \overline{T}_{\text{av}} \le 2\,T_{\text{opt}} - T_{\text{base}} \qquad \text{5:3.1.4}$$

$$tstrs = 1 \qquad \text{when } \overline{T}_{\text{av}} > 2\,T_{\text{opt}} - T_{\text{base}} \qquad \text{5:3.1.5}$$

where $tstrs$ is daily temperature stress ($0\text{--}1$), $\overline{T}_{\text{av}}$ is mean daily air temperature ($^{\circ}\text{C}$), $T_{\text{base}}$ is the plant base temperature for growth ($^{\circ}\text{C}$), and $T_{\text{opt}}$ is the plant optimal growth temperature ($^{\circ}\text{C}$). Figure 5:3-1 shows the legacy exponential response curve for $T_{\text{base}} = 0\,^{\circ}\text{C}$ and $T_{\text{opt}} = 15\,^{\circ}\text{C}$.

![Figure 5:3-1: Impact of mean air temperature on plant growth for a plant with T_base = 0 C and T_opt = 15 C](../../../../.gitbook/assets/ag1.jpg)

In SWAT+, however, the legacy exponential curve is unconditionally overwritten by a sine-based APEX temperature stress equation before returning the daily temperature satisfaction factor, which replaces Equations 5:3.1.2–5:3.1.5 at runtime:

$$1 - tstrs = \max\!\left(0,\,\min\!\left(1,\,\sin\!\left[1.5707\,\frac{\overline{T}_{\text{av}} - T_{\text{base}}}{T_{\text{opt}} - T_{\text{base}}}\right]\right)\right)$$

### Source Code Implementation

**Classification: Replaced with suspected defect (`pl_tstr` overwrites Equations 5:3.1.2–5:3.1.5 with the APEX sine curve using a `.or.` condition that is always true).**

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

By source reading, lines 69–77 completely overwrite the legacy exponential values (including the frost kill check at line 64); moreover, `rto > 0. .or. rto < 2.` at line 70 is a tautology for all real `rto`, so the `else` branch at line 73 cannot be reached (clamped afterward to `[0, 1]` at lines 76–77, so periodic behavior occurs when `rto` lies outside `[0, 2]`).

Table: SWAT+ input variables that pertain to temperature stress.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $T_{\text{opt}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_opt` | Optimal temperature in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| $1 - tstrs$ | `pcom(j)%plstr(ipl)%strst` | Computed via APEX sine overwrite in `pl_tstr` |

### Related literature

Equations 5:3.1.2–5:3.1.5 follow Neitsch et al. (2011).

### Changes from SWAT 2009

`pl_tstr` evaluates the legacy SWAT 2009 exponential temperature stress curves (Equations 5:3.1.2–5:3.1.5) and frost threshold, then unconditionally overwrites `strst` with the APEX sine equation (`Sin(1.5707 * rto)`).
