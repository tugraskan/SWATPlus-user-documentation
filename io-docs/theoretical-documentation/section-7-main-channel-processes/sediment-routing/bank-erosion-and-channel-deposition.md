# Bank Erosion and Channel Deposition

High flows can erode cohesive channel banks and add fresh sediment and nutrients directly to the reach. A fixed fraction of that newly eroded bank material settles immediately within the reach before water routing.

Bank clay content increases cohesion and raises the critical velocity at which the velocity response reaches half its maximum:

$$
v_{\text{cr,bank}} = (0.696\,\text{m/s}) \exp(0.0202\,C) \qquad \text{7:2.2.1}
$$

where $v_{\text{cr,bank}}$ is bank critical velocity ($\text{m/s}$) and $C$ is bank clay content in percent ($0\text{–}100$).

Daily lateral bank retreat scales a width-based maximum retreat depth by two smooth logistic responses—one to a bend-adjusted velocity measure (evaluated from channel sinuosity and the peak rating-curve velocity described in [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)), and one to peak discharge relative to $60\%$ of unadjusted rating-curve bankfull discharge:

$$
D_{\max} = \frac{0.02}{3.65}\,W_{\text{bf}} \qquad \text{7:2.2.2}
$$

where $D_{\max}$ is maximum daily lateral retreat depth ($\text{m}$) and $W_{\text{bf}}$ is bankfull channel width ($\text{m}$).

$$
D_{\text{bank}} = \frac{D_{\max}}{\left[1 + \exp\!\bigl(-2(R_v - 1)\bigr)\right]\left[1 + \exp\!\bigl(-20(R_Q - 1)\bigr)\right]} \qquad \text{7:2.2.3}
$$

where $D_{\text{bank}}$ is daily lateral retreat depth ($\text{m}$), $D_{\max}$ is maximum daily retreat depth ($\text{m}$), $R_v$ is the ratio of the bend-adjusted velocity measure to bank critical velocity, and $R_Q$ is the dimensionless ratio of peak discharge to $0.6$ times unadjusted bankfull discharge.

Applying the daily retreat depth across bankfull depth and the full reach length gives the eroded bank sediment mass:

$$
M_{\text{bank}} = D_{\text{bank}} H_{\text{bf}} L \rho_b \qquad \text{7:2.2.4}
$$

where:

- $M_{\text{bank}}$ is sediment mass eroded from the bank ($\text{t}$).
- $D_{\text{bank}}$ is daily lateral retreat depth ($\text{m}$).
- $H_{\text{bf}}$ is bankfull depth ($\text{m}$).
- $L$ is reach length ($\text{m}$).
- $\rho_b$ is dry bulk density ($\text{t}/\text{m}^3$).

A fixed fraction of the fresh bank sediment redeposits in the reach before water routing; organic nitrogen and sediment-bound phosphorus redeposit using the same constituent enrichment ratios applied on the floodplain:

$$
M_{\text{dep}} = f_{\text{dep}} M_{\text{bank}} \qquad \text{7:2.2.5}
$$

where $M_{\text{dep}}$ is fresh bank sediment deposited in the channel ($\text{t}$), $f_{\text{dep}}$ is the dimensionless redeposition fraction, and $M_{\text{bank}}$ is eroded bank sediment mass ($\text{t}$).

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 7:2.2.1 Bank critical velocity | Combined built-in coefficients (`0.8 * 1.0 * 0.87 = 0.696`); `cov` is reset to `1.0` and `vcr_coef` is unused. |
| 7:2.2.2–7:2.2.4 Lateral bank retreat & eroded mass | Empirical velocity and discharge logistics with `w_yr` reset to `0.02`, sinuosity floored at `1.05`, and full reach length (`arc_len_fr` unused). |
| 7:2.2.5 Fresh bank channel deposition | Direct fraction `wash_bed_fr` subtracted from `ht1`, with particulate N/P enrichment ratios applied. |

**Bank retreat and erosion mass — hardcoded overrides and mixed-unit velocity.** After [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L86-L87) floors sinuosity at `1.05`, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L213-L238) forms the velocity ratio $R_v$ and discharge ratio $R_Q$ as:

$$
b = \begin{cases} s^{0.38}, & s \le 2.0, \\ 1.3, & s > 2.0, \end{cases}
\qquad u = 0.33\,b + 0.66\,v,
\qquad R_v = \frac{u}{v_{\text{cr,bank}}},
\qquad R_Q = \frac{Q_{\text{pk}}}{0.6\,Q_{\text{bf}}}
$$

where $b$ is the dimensionless bend factor, $s$ is floored channel sinuosity, $u$ is the numerical velocity measure (adding dimensionless $b$ directly to peak rating-curve velocity $v$ in m/s), $Q_{\text{pk}}$ is estimated peak discharge ($\text{m}^3/\text{s}$), and $Q_{\text{bf}}$ is unadjusted bankfull discharge ($\text{m}^3/\text{s}$).

```fortran
      sd_ch(ich)%cov = 1.0
      veg_fac = sd_ch(ich)%cov
      cohes_fac = 0.87 * exp (0.0202 * sd_ch(ich)%ch_clay)
      vel_cr = 0.8 * veg_fac * cohes_fac  !!jga - 0.5 could be the vcr factor not being used
      if (sd_ch(ich)%sinu <= 2.0) then
        vel_bend = sd_ch(ich)%sinu ** 0.38
      else
        vel_bend = 1.3
      end if
      vel_rch = 0.33 * vel_bend + 0.66 * vel
      
      !! bank erosion m/yr
      vel_bf = ch_rcurv(ich)%elev(2)%vel
      sd_ch(ich)%w_yr = 0.02
      e_max = (sd_ch(ich)%w_yr * sd_ch(ich)%chw) / 3.65  !(3.65 * (1. - (vel_cr / (0.8 * vel_bf))))
      e_max = amax1 (0., e_max)
      !e_max = 0.03
      v_vc = vel_rch / vel_cr
      q_q1 = peakrate / (0.6 * ch_rcurv(ich)%elev(2)%flo_rate)
      vc_coef = 1. / (1. + exp(- 2. * (v_vc - 1.)))
      q_coef = 1. / (1. + exp(- 20. * (q_q1 - 1.)))
      ebank_m = e_max * vc_coef * q_coef

      !! mass of sediment eroded -> t = bankcut (m) * depth (m) * bd (t/m3) * lengthcut (km) * 1000. (m/km)
      ebank_t = ebank_m * sd_ch(ich)%chd * sd_ch(ich)%ch_bd * sd_ch(ich)%chl * 1000.
      bank_ero%sed = ebank_t
```

Associated organic N, sediment-bound P, and soluble P are computed from bank nutrient concentrations (`n_conc`, `p_conc`, `p_bio`, dividing by `1000.` to convert t·mg/kg to kg) and added to `ht1` in [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L241-L248). While `ebank_m` and `ebank_t` are recorded in `ch_morph` and `ch_morph_ord`, and `ebank_t` alone is added to `bsn_sedbud` after the skip years ([lines 307–322](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L307-L322)), [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L34) leaves its local `ebank_m` at `0.`, so `chsd_d%deg_bank_m` reports zero ([line 428](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L428)).

**Fresh bank redeposition — direct.** [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L268-L271) removes the redeposited share of fresh bank sediment and enriched particulate N/P from `ht1`:

```fortran
      ch_dep%sed = sd_ch(ich)%wash_bed_fr * bank_ero%sed
      ch_dep%orgn = sd_ch(ich)%n_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%orgn
      ch_dep%sedp = sd_ch(ich)%p_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%sedp
      ht1 = ht1 - ch_dep
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bank clay $C$ and critical velocity $v_{\text{cr,bank}}$ | `ch_clay`, `vel_cr` | [clay](../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) (%) with built-in `0.8 * 0.87` and `0.0202`; [cov_fact](../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md) forced to `1.0`; [eq_slp](../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md) unused |
| Sinuosity $s$, bend factor $b$, velocity ratio $R_v$ | `sinu`, `vel_bend`, `vel_rch`, `v_vc` | [sinu](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md) floored at `1.05`; built-in `0.38`, `1.3`, `0.33`, `0.66` |
| Max and daily retreat $D_{\max}$, $D_{\text{bank}}$ | `e_max`, `ebank_m` | [erod_fact](../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md) forced to `w_yr = 0.02`; built-in divisor `3.65` and zero floor |
| Discharge ratio $R_Q$ and logistic responses | `q_q1`, `vc_coef`, `q_coef` | Peak vs. `0.6 * elev(2)%flo_rate`; built-in slopes `2.` and `20.` |
| Dimensions and density $W_{\text{bf}}$, $H_{\text{bf}}$, $L$, $\rho_b$ | `chw`, `chd`, `chl`, `ch_bd` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km $\to$ m via `1000.`), [dry_bd](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) |
| Eroded bank mass $M_{\text{bank}}$ | `ebank_t`, `bank_ero%sed` | Uses full reach length ([arc_len_fr](../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) unused) |
| Bank nutrients | `bank_ero%orgn`, `sedp`, `solp` | Computed from [n\_conc](../../../introduction-1/channels/hyd-sed-lte.cha/hc_erod.md), [p\_conc](../../../introduction-1/channels/hyd-sed-lte.cha/hc_ht.md), and [p\_bio](../../../introduction-1/channels/hyd-sed-lte.cha/hc_len.md) |
| Redeposition fraction $f_{\text{dep}}$ and deposit $M_{\text{dep}}$ | `wash_bed_fr`, `ch_dep%*` | [wash_bed_fr](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) applied to fresh bank sediment and N/P enriched by [n_dep_enr](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) and [p_dep_enr](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) |

### Changes from SWAT 2009

SWAT 2009 used excess shear stress for cohesive bank erosion and limited total erosion by sediment transport capacity ([SWAT 2009 Theoretical Documentation, §7:2.2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)). SWAT+ replaces that calculation with smooth logistic velocity and discharge responses for bank retreat and subtracts a fixed redeposited fraction of fresh bank material before routing.

### Related literature

- Hanson, G. J., and A. Simon (2001). *Erodibility of cohesive streambeds in the loess area of the Midwestern USA*. *Hydrological Processes*, 15, 23–38. Excess-shear cohesive erodibility background cited in SWAT 2009. [References](../../references.md)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute Technical Report 406, §7:2.2.2. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)
