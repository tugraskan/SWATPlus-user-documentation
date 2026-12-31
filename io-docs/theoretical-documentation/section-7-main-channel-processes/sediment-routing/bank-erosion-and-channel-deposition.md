# Bank Erosion and Channel Deposition

High flows can erode cohesive channel banks and add fresh sediment and nutrients directly to the reach. A fixed fraction of that newly eroded bank material settles immediately within the reach before water routing.

Bank clay content increases cohesion and raises the critical velocity at which the velocity response reaches half its maximum:

$$
v_{\text{cr,bank}} = (0.696\,\text{m/s}) \exp(0.0202\,C) \qquad \text{7:2.2.4}
$$

where:

- $v_{\text{cr,bank}}$ is bank critical velocity (m/s).
- $C$ is bank clay content in percent (0–100).

Daily lateral bank retreat scales a width-based maximum retreat depth by two smooth logistic responses—one to a bend-adjusted velocity measure (evaluated from channel sinuosity and the peak rating-curve velocity described in [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)), and one to peak discharge relative to $60\%$ of unadjusted rating-curve bankfull discharge:

$$
D_{\max} = \frac{0.02}{3.65}\,W_{\text{bf}} \qquad \text{7:2.2.5}
$$

where:

- $D_{\max}$ is maximum daily lateral retreat depth (m).
- $W_{\text{bf}}$ is bankfull channel width (m).

$$
D_{\text{bank}} = \frac{D_{\max}}{\left[1 + \exp\!\bigl(-2(R_v - 1)\bigr)\right]\left[1 + \exp\!\bigl(-20(R_Q - 1)\bigr)\right]} \qquad \text{7:2.2.6}
$$

where:

- $D_{\text{bank}}$ is daily lateral retreat depth (m).
- $D_{\max}$ is maximum daily retreat depth (m).
- $R_v$ is the ratio of the bend-adjusted velocity measure to bank critical velocity.
- $R_Q$ is the ratio of peak discharge to 0.6 times unadjusted bankfull discharge.

Applying the daily retreat depth across bankfull depth and the full reach length gives the eroded bank sediment mass:

$$
M_{\text{bank}} = D_{\text{bank}} H_{\text{bf}} L \rho_b \qquad \text{7:2.2.7}
$$

where:

- $M_{\text{bank}}$ is sediment mass eroded from the bank (t).
- $D_{\text{bank}}$ is daily lateral retreat depth (m).
- $H_{\text{bf}}$ is bankfull depth (m).
- $L$ is reach length (m).
- $\rho_b$ is dry bulk density (t/m³).

A fixed fraction of the fresh bank sediment redeposits in the reach before water routing; organic nitrogen and sediment-bound phosphorus redeposit using the same constituent enrichment ratios applied on the floodplain:

$$
M_{\text{dep}} = f_{\text{dep}} M_{\text{bank}} \qquad \text{7:2.2.8}
$$

where:

- $M_{\text{dep}}$ is fresh bank sediment deposited in the channel (t).
- $f_{\text{dep}}$ is the dimensionless redeposition fraction.
- $M_{\text{bank}}$ is eroded bank sediment mass (t).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Bank critical velocity | 7:2.2.4 | Direct; see known implementation issues below. |
| Lateral retreat and eroded mass | 7:2.2.5–7:2.2.7 | Direct, with the annual width rate fixed at `0.02` and the full reach length used. |
| Fresh bank redeposition | 7:2.2.8 | Direct. |

**Bank retreat and erosion mass.** After [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L86-L87) floors sinuosity at `1.05`, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L213-L238) forms the velocity ratio $R_v$ and discharge ratio $R_Q$ as:

$$
b = \begin{cases} s^{0.38}, & s \le 2.0, \\ 1.3, & s > 2.0, \end{cases}
\qquad u = 0.33\,b + 0.66\,v,
\qquad R_v = \frac{u}{v_{\text{cr,bank}}},
\qquad R_Q = \frac{Q_{\text{pk}}}{0.6\,Q_{\text{bf}}}
$$

where:

- $b$ is the dimensionless bend factor.
- $s$ is channel sinuosity, at least 1.05.
- $u$ is the velocity measure, which adds the dimensionless $b$ to the velocity.
- $v$ is the rating-curve velocity at the peak (m/s).
- $R_v$ is the velocity ratio.
- $Q_{\text{pk}}$ is estimated peak discharge (m³/s).
- $Q_{\text{bf}}$ is unadjusted bankfull discharge (m³/s).
- $R_Q$ is the discharge ratio.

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

Associated organic N, sediment-bound P, and soluble P are computed from bank nutrient concentrations (`n_conc`, `p_conc`, `p_bio`, dividing by `1000.` to convert t·mg/kg to kg) and added to `ht1` in [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L241-L248).

**Fresh bank redeposition — direct.** [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L268-L271) removes the redeposited share of fresh bank sediment and enriched particulate N/P from `ht1`:

```fortran
      ch_dep%sed = sd_ch(ich)%wash_bed_fr * bank_ero%sed
      ch_dep%orgn = sd_ch(ich)%n_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%orgn
      ch_dep%sedp = sd_ch(ich)%p_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%sedp
      ht1 = ht1 - ch_dep
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C$ | `ch_clay` | [clay](../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) in `hyd-sed-lte.cha` (%) |
| $v_{\text{cr,bank}}$ | `vel_cr` | Calculated (m/s) |
| $s$ | `sinu` | [sinu](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md), raised to 1.05 if smaller |
| $b$, $u$, $v$ | `vel_bend`, `vel_rch`, `vel` | Calculated |
| $R_v$, $R_Q$ | `v_vc`, `q_q1` | Calculated |
| $Q_{\text{pk}}$, $Q_{\text{bf}}$ | `peakrate`, `ch_rcurv(ich)%elev(2)%flo_rate` | Calculated (m³/s) |
| $D_{\max}$, $D_{\text{bank}}$ | `e_max`, `ebank_m` | Calculated (m) |
| $W_{\text{bf}}$, $H_{\text{bf}}$ | `chw`, `chd` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) (m) |
| $L$ | `chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km, converted to m) |
| $\rho_b$ | `ch_bd` | [dry_bd](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) (t/m³) |
| $M_{\text{bank}}$ | `ebank_t`, `bank_ero%sed` | Calculated (t) |
| $f_{\text{dep}}$ | `wash_bed_fr` | [wash_bed_fr](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) in `sed_nut.cha` |
| $M_{\text{dep}}$ | `ch_dep%sed` | Calculated (t) |

Bank nutrients use [n\_conc](../../../introduction-1/channels/hyd-sed-lte.cha/hc_erod.md), [p\_conc](../../../introduction-1/channels/hyd-sed-lte.cha/hc_ht.md), and [p\_bio](../../../introduction-1/channels/hyd-sed-lte.cha/hc_len.md). Redeposited nitrogen and phosphorus use [n\_dep\_enr](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) and [p\_dep\_enr](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md). The inputs [cov\_fact](../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md), [erod\_fact](../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md), [eq\_slp](../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md), and [arc\_len\_fr](../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) do not affect the result.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Bank inputs have no effect:** [`sd_channel_sediment3.f90#L213-L227`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L213-L227) sets the cover factor to 1 and the annual width rate to 0.02 before using them, and no longer applies the equilibrium slope, so `cov_fact`, `erod_fact`, and `eq_slp` do not change bank erosion (from source reading).
* **Mixed units in the velocity:** [`sd_channel_sediment3.f90#L217-L222`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L217-L222) adds the dimensionless bend factor to the flow velocity (from source reading).
* **Width rate divided by the wrong number of days:** [`sd_channel_sediment3.f90#L224-L227`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L224-L227) divides the annual width rate by 3.65 instead of 365 in the daily limit (from source reading).
* **Retreat depth is reported as zero:** [`sd_channel_control3.f90#L428`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L428) reports a local variable that stays zero instead of the calculated bank retreat (from source reading).

</details>

### Changes from SWAT 2009

- Bank retreat follows smooth responses to velocity and peak discharge. The SWAT 2009 physically based option used excess shear stress.
- A fixed fraction of the newly eroded material is deposited again before routing.
- Erosion is not limited by a sediment transport capacity.

### Related literature

- Hanson, G. J., and A. Simon. (2001). Erodibility of cohesive streambeds in the loess area of the Midwestern USA. *Hydrological Processes* 15:23–38.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:2.2.2, pp. 450–452. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)
