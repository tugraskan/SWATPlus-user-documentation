# Bank Erosion and Channel Deposition

High flows can erode cohesive channel banks and add fresh sediment and nutrients directly to the reach. A fixed fraction of that newly eroded bank material settles immediately within the reach before water routing.

Bank clay content increases cohesion and raises the critical velocity at which the velocity response reaches half its maximum:

$$
v_{\text{cr,bank}} = 0.696 \exp(0.0202\,C) \qquad \text{7:2.2.1}
$$

where:

- $v_{\text{cr,bank}}$ is bank critical velocity ($\text{m/s}$).
- $C$ is bank clay content in percent ($0\text{–}100$).

Flow moves faster along the outer bank of a bend. A bend factor represents this effect and increases with sinuosity up to a constant value for strongly meandering reaches:

$$
b = \begin{cases} s^{0.38}, & s \le 2.0 \\ 1.3, & s > 2.0 \end{cases} \qquad \text{7:2.2.2}
$$

where:

- $b$ is the dimensionless bend factor.
- $s$ is the sinuosity of the reach (dimensionless).

The bend-adjusted velocity combines this factor with the peak velocity described in [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md):

$$
u = 0.33\,b + 0.66\,v \qquad \text{7:2.2.3}
$$

where:

- $u$ is the bend-adjusted velocity measure ($\text{m/s}$).
- $b$ is the dimensionless bend factor.
- $v$ is the mean velocity at peak discharge ($\text{m/s}$).

The coefficient of the bend factor is empirical and carries units of meters per second. Two ratios compare the flow with its erosion thresholds:

$$
R_v = \frac{u}{v_{\text{cr,bank}}} \qquad \text{7:2.2.4}
$$

where:

- $R_v$ is the dimensionless velocity ratio.
- $u$ is the bend-adjusted velocity measure ($\text{m/s}$).
- $v_{\text{cr,bank}}$ is bank critical velocity ($\text{m/s}$).

$$
R_Q = \frac{Q_{\text{peak}}}{0.6\,Q_{\text{bf}}} \qquad \text{7:2.2.5}
$$

where:

- $R_Q$ is the dimensionless discharge ratio.
- $Q_{\text{peak}}$ is the estimated daily peak discharge ($\text{m}^3/\text{s}$).
- $Q_{\text{bf}}$ is the bankfull discharge from the rating curve ($\text{m}^3/\text{s}$).

Daily lateral bank retreat scales a width-based maximum retreat depth by two smooth logistic responses, one to each ratio:

$$
D_{\max} = \frac{0.02}{3.65}\,W_{\text{bf}} \qquad \text{7:2.2.6}
$$

where:

- $D_{\max}$ is maximum daily lateral retreat depth ($\text{m}$).
- $W_{\text{bf}}$ is bankfull channel width ($\text{m}$).

$$
D_{\text{bank}} = \frac{D_{\max}}{\left[1 + \exp\!\bigl(-2(R_v - 1)\bigr)\right]\left[1 + \exp\!\bigl(-20(R_Q - 1)\bigr)\right]} \qquad \text{7:2.2.7}
$$

where:

- $D_{\text{bank}}$ is daily lateral retreat depth ($\text{m}$).
- $D_{\max}$ is maximum daily lateral retreat depth ($\text{m}$).
- $R_v$ is the dimensionless velocity ratio.
- $R_Q$ is the dimensionless discharge ratio.

Applying the daily retreat depth across bankfull depth and the full reach length gives the eroded bank sediment mass:

$$
M_{\text{bank}} = D_{\text{bank}} H_{\text{bf}} L \rho_b \qquad \text{7:2.2.8}
$$

where:

- $M_{\text{bank}}$ is sediment mass eroded from the bank (metric tons).
- $D_{\text{bank}}$ is daily lateral retreat depth ($\text{m}$).
- $H_{\text{bf}}$ is bankfull depth ($\text{m}$).
- $L$ is reach length ($\text{m}$).
- $\rho_b$ is dry bulk density (metric tons per cubic meter).

A fixed fraction of the fresh bank sediment redeposits in the reach before water routing; organic nitrogen and sediment-bound phosphorus redeposit using the same constituent enrichment ratios applied on the floodplain:

$$
M_{\text{dep}} = f_{\text{dep}} M_{\text{bank}} \qquad \text{7:2.2.9}
$$

where:

- $M_{\text{dep}}$ is fresh bank sediment deposited in the channel (metric tons).
- $f_{\text{dep}}$ is the dimensionless redeposition fraction.
- $M_{\text{bank}}$ is sediment mass eroded from the bank (metric tons).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:2.2.1 Bank critical velocity | $v_{\text{cr,bank}} = 0.696 \exp(0.0202\,C)$ | **SWAT+ addition**. The coefficient is the product of 0.8, a cover factor fixed at 1.0, and 0.87. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L213-L216) |
| 7:2.2.2 Bend factor | $b = s^{0.38}$ for $s \le 2.0$, otherwise 1.3 | **SWAT+ addition**. Sinuosity is at least 1.05. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L217-L221) |
| 7:2.2.3 Bend-adjusted velocity | $u = 0.33\,b + 0.66\,v$ | **SWAT+ addition**. Uses the rating-curve velocity at peak discharge. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L222) |
| 7:2.2.4 Velocity ratio | $R_v = \frac{u}{v_{\text{cr,bank}}}$ | **SWAT+ addition**. Drives the velocity response. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L230) |
| 7:2.2.5 Discharge ratio | $R_Q = \frac{Q_{\text{peak}}}{0.6\,Q_{\text{bf}}}$ | **SWAT+ addition**. Uses the unadjusted bankfull discharge. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L231) |
| 7:2.2.6 Maximum daily retreat | $D_{\max} = \frac{0.02}{3.65}\,W_{\text{bf}}$ | **SWAT+ addition**. The annual rate is fixed at 0.02, which overrides the input. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L226-L228) |
| 7:2.2.7 Daily bank retreat | $D_{\text{bank}} = \frac{D_{\max}}{\left[1 + \exp\!\bigl(-2(R_v - 1)\bigr)\right]\left[1 + \exp\!\bigl(-20(R_Q - 1)\bigr)\right]}$ | **SWAT+ addition**. Product of the maximum retreat and the two logistic responses. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L232-L234) |
| 7:2.2.8 Eroded bank mass | $M_{\text{bank}} = D_{\text{bank}} H_{\text{bf}} L \rho_b$ | **SWAT+ addition**. Uses the full reach length. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L237-L238) |
| 7:2.2.9 Fresh bank redeposition | $M_{\text{dep}} = f_{\text{dep}} M_{\text{bank}}$ | **SWAT+ addition**. Particulate nutrients settle with the same fraction and their enrichment ratios. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L268-L271) |
| Excess shear stress erosion | Not an equation | **Not implemented**. Bank retreat does not use shear stress or an erodibility coefficient. |

**Bank retreat and erosion mass — hardcoded overrides and mixed-unit velocity.** After [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L86-L87) floors sinuosity at `1.05`, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L213-L238) forms the two ratios and the retreat depth. The velocity measure adds the dimensionless bend factor directly to the peak velocity:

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

Inputs and state used on this page:

- Bank nutrients: `bank_ero%orgn`, `sedp`, `solp`. Computed from [n\_conc](../../../introduction-1/channels/hyd-sed-lte.cha/hc_erod.md), [p\_conc](../../../introduction-1/channels/hyd-sed-lte.cha/hc_ht.md), and [p\_bio](../../../introduction-1/channels/hyd-sed-lte.cha/hc_len.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bank clay $C$ and critical velocity $v_{\text{cr,bank}}$ | `ch_clay`, `vel_cr` | [clay](../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) (%) with built-in `0.8 * 0.87` and `0.0202`; [cov_fact](../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md) forced to `1.0`; [eq_slp](../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md) unused |
| Sinuosity $s$, bend factor $b$, velocities $v$ and $u$, velocity ratio $R_v$ | `sinu`, `vel_bend`, `vel`, `vel_rch`, `v_vc` | [sinu](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md) floored at `1.05`; built-in `0.38`, `1.3`, `0.33`, `0.66` |
| Max and daily retreat $D_{\max}$, $D_{\text{bank}}$ | `e_max`, `ebank_m` | [erod_fact](../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md) forced to `w_yr = 0.02`; built-in divisor `3.65` and zero floor |
| Discharge ratio $R_Q$, peak $Q_{\text{peak}}$, bankfull $Q_{\text{bf}}$ | `q_q1`, `vc_coef`, `q_coef` | Peak vs. `0.6 * elev(2)%flo_rate`; built-in slopes `2.` and `20.` |
| Dimensions and density $W_{\text{bf}}$, $H_{\text{bf}}$, $L$, $\rho_b$ | `chw`, `chd`, `chl`, `ch_bd` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km $\to$ m via `1000.`), [dry_bd](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) |
| Eroded bank mass $M_{\text{bank}}$ | `ebank_t`, `bank_ero%sed` | Uses full reach length ([arc_len_fr](../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) unused) |
| Redeposition fraction $f_{\text{dep}}$ and deposit $M_{\text{dep}}$ | `wash_bed_fr`, `ch_dep%*` | [wash_bed_fr](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) applied to fresh bank sediment and N/P enriched by [n_dep_enr](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) and [p_dep_enr](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) |

### Changes from SWAT 2009

SWAT 2009 used excess shear stress for cohesive bank erosion and limited total erosion by sediment transport capacity. SWAT+ replaces that calculation with smooth logistic velocity and discharge responses for bank retreat and subtracts a fixed redeposited fraction of fresh bank material before routing.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:2.2.2, Eq. 7:2.2.8–7:2.2.35 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Hanson, G. J. and A. Simon.  2001.  Erodibility of cohesive streambeds in the loess area of the Midwestern USA.  Hydrological Processes, 15:23-38.
