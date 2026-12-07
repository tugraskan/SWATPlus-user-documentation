# Bank, Bed Erosion, and Floodplain Deposition

High flows can spread sediment across the floodplain and erode the channel banks during the same event. Floodplain trapping acts on the incoming sediment. Bank retreat supplies fresh material, some of which settles back into the channel. Potential bed incision describes a separate change in channel shape.

### Overbank flow and floodplain deposition

A daily mean discharge smooths over the flood peak that can drive overbank flow. The peak estimate scales the mean discharge by a factor that increases as drainage area decreases.

$$
Q_{\text{pk}} = k_{\text{pk}} \left[1+2.66\left(\frac{A_{\text{dr}}}{A_0}\right)^{-0.3}\right]\frac{V_{\text{in}}}{\Delta t}
$$

where

- $Q_{\text{pk}}$ is estimated peak discharge ($\text{m}^3/\text{s}$).
- $k_{\text{pk}}$ is the dimensionless peak-flow multiplier.
- $A_{\text{dr}}$ is drainage area ($\text{km}^2$).
- $A_0$ is the reference area ($1\,\text{km}^2$).
- $V_{\text{in}}$ is incoming water volume before direct channel rainfall ($\text{m}^3$).
- $\Delta t$ is the number of seconds in a day ($86{,}400\,\text{s}$).

The peak is compared with an adjusted bankfull discharge. The estimated overbank fraction rises smoothly toward 0.8 and reaches 0.4 when the peak equals the adjusted bankfull discharge.

$$
f_{\text{ob}} = 0.8 \frac{Q_{\text{pk}}^3}{Q_{\text{pk}}^3 + Q_{\text{bf,adj}}^3}
$$

where $f_{\text{ob}}$ is the dimensionless overbank fraction, $Q_{\text{pk}}$ is estimated peak discharge ($\text{m}^3/\text{s}$), and $Q_{\text{bf,adj}}$ is the rating-curve bankfull discharge times a dimensionless adjustment ($\text{m}^3/\text{s}$).

The floodplain exchanges described here apply when $f_{\text{ob}}>0.05$. The overbank volume is then proportional to the inflow volume after direct rainfall is added.

$$
V_{\text{ob}} = f_{\text{ob}} V_{\text{rain}}
$$

where $V_{\text{ob}}$ is overbank water volume for the day ($\text{m}^3$), $f_{\text{ob}}$ is the dimensionless overbank fraction, and $V_{\text{rain}}$ is incoming water volume including direct channel rainfall ($\text{m}^3$).

For a given overbank volume, a larger floodplain presents more area for settling. The effective floodplain area uses a width five times the channel width, extended along the full reach.

$$
\eta_{\text{fp}} = 1 - \exp\!\left(-\frac{\ell_0 A_{\text{fp}}}{V_{\text{ob}}}\right)
$$

where $\eta_{\text{fp}}$ is dimensionless trap efficiency, $\ell_0$ is an implicit settling distance of $1\,\text{m}$ for the daily calculation, $A_{\text{fp}}$ is effective floodplain area ($\text{m}^2$), and $V_{\text{ob}}$ is daily overbank water volume ($\text{m}^3$).

The sediment trapped is the incoming sediment assigned to overbank water multiplied by the trap efficiency.

$$
M_{\text{fp}} = \eta_{\text{fp}} f_{\text{ob}} M_{\text{in}}
$$

where $M_{\text{fp}}$ is sediment deposited on the floodplain ($\text{t}$), $\eta_{\text{fp}}$ is dimensionless trap efficiency, $f_{\text{ob}}$ is the dimensionless overbank fraction, and $M_{\text{in}}$ is incoming sediment mass before floodplain deposition or wetland diversion ($\text{t}$).

The same two fractions act on the incoming organic nitrogen and sediment-bound phosphorus loads, each scaled by its own deposition enrichment ratio.

$$
M_{\text{fp},j} = \eta_{\text{fp}} f_{\text{ob}} E_j M_{\text{in},j}
$$

where

- $M_{\text{fp},j}$ is deposited mass of constituent $j$ ($\text{kg}$).
- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $E_j$ is the dimensionless enrichment ratio for constituent $j$.
- $M_{\text{in},j}$ is incoming mass of constituent $j$ ($\text{kg}$).

### Cohesive bank retreat and channel deposition

Clay increases bank cohesion. In the empirical bank-retreat relation, more clay raises the reference velocity at which the velocity response reaches half its maximum.

$$
v_{\text{cr,bank}} = (0.696\,\text{m/s}) \exp(0.0202 C)
$$

where $v_{\text{cr,bank}}$ is bank critical velocity ($\text{m/s}$) and $C$ is the numerical clay content in percent, on a scale of 0 to 100.

Bank retreat increases smoothly with both a bend-adjusted velocity measure and peak discharge. The velocity response reaches one-half when its measure equals the clay-based reference value. The discharge response reaches one-half at 60% of the unadjusted rating-curve bankfull discharge. The product of these two responses scales the maximum retreat depth. The daily relation uses a fixed multiplier on bankfull width.

$$
D_{\max} = \frac{0.02}{3.65} W_{\text{bf}}
$$

where $D_{\max}$ is maximum daily retreat depth ($\text{m}$), $0.02/3.65$ is the dimensionless empirical multiplier for the daily step, and $W_{\text{bf}}$ is nonnegative bankfull width ($\text{m}$).

$$
D_{\text{bank}} = \frac{D_{\max}}{[1+\exp(-2(R_v-1))][1+\exp(-20(R_Q-1))]}
$$

where $D_{\text{bank}}$ is lateral retreat depth over the day ($\text{m}$), $D_{\max}$ is the maximum retreat depth for that calculation ($\text{m}$) proportional to bankfull width, $R_v$ is the numerical bend-adjusted velocity measure divided by the bank critical velocity, and $R_Q$ is the dimensionless ratio of peak discharge to 60% of unadjusted bankfull discharge.

Multiplying the daily retreat depth by bankfull depth and the full reach length gives the volume of material removed from one bank.

$$
M_{\text{bank}} = D_{\text{bank}} H_{\text{bf}} L \rho_b
$$

where

- $M_{\text{bank}}$ is sediment mass eroded from the bank ($\text{t}$).
- $D_{\text{bank}}$ is lateral retreat depth ($\text{m}$).
- $H_{\text{bf}}$ is bankfull depth ($\text{m}$).
- $L$ is reach length ($\text{m}$).
- $\rho_b$ is dry bulk density ($\text{t}/\text{m}^3$).

Some of the fresh bank material settles in the reach before water routing. The deposited load also carries organic nitrogen and sediment-bound phosphorus, which use the same constituent-specific enrichment ratios as floodplain deposition.

$$
M_{\text{dep}} = f_{\text{dep}} M_{\text{bank}}
$$

where $M_{\text{dep}}$ is fresh bank sediment deposited in the channel ($\text{t}$), $f_{\text{dep}}$ is the dimensionless fraction redeposited, and $M_{\text{bank}}$ is fresh bank sediment mass ($\text{t}$).

### Potential bed incision

For a bed with positive median grain size and slope greater than $10^{-6}\,\text{m/m}$, the critical velocity increases with grain size. Potential incision is calculated when the rating-curve mean cross-sectional velocity at the estimated peak exceeds that threshold.

$$
v_{\text{cr,bed}} = (0.293\,\text{m/s}) \sqrt{\frac{d_{50}}{1\,\text{mm}}}
$$

where $v_{\text{cr,bed}}$ is bed critical velocity ($\text{m/s}$) and $d_{50}$ is median bed grain diameter ($\text{mm}$).

$$
D_{\text{bed}} = (10^{-4}\,\text{m}) \left(\frac{v}{v_{\text{cr,bed}}}\right)^{\beta}
$$

where $D_{\text{bed}}$ is potential incision depth for the daily calculation ($\text{m}$), $v$ is the rating-curve velocity at peak discharge ($\text{m/s}$), $v_{\text{cr,bed}}$ is the bed critical velocity ($\text{m/s}$), and $\beta$ is a dimensionless exponent. The calculated depth is zero when the slope or velocity test fails.

$$
M_{\text{bed,pot}} = D_{\text{bed}} W_{\text{bf}} L \rho_b
$$

where

- $M_{\text{bed,pot}}$ is potential eroded bed mass ($\text{t}$).
- $D_{\text{bed}}$ is potential incision depth ($\text{m}$).
- $W_{\text{bf}}$ is bankfull width ($\text{m}$).
- $L$ is reach length ($\text{m}$).
- $\rho_b$ is dry bulk density ($\text{t}/\text{m}^3$).

The incision calculation generates morphology and sediment-budget diagnostics. The [suspended sediment balance](sediment-routing-in-stream-channels/README.md) includes fresh bank material after redeposition.

### Source Code Implementation

- **Inputs and overbank fraction.** [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L76-L93) leaves the four hardcoded resets for `bankfull_flo`, `fp_inun_days`, `d50` and `bed_exp` commented out and gets `vel` from the rating curve at `peakrate`. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L108-L138) overwrites the earlier estimates of `fr_ob` and `flovol_ob` with the cubic overbank fraction and its corresponding volume when `fr_ob > 0.05`. On this branch the cubic fraction is used for deposition even when the peak is below adjusted bankfull. The preliminary expressions divide by `bf_flow` and the initializer can set its multiplier to zero. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L97-L102)
- **Floodplain trapping.** [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L162) computes and clamps a logarithmic trap efficiency using `fp_inun_days`, then overwrites it at line 151 with `1. - exp(-fp_m2 / flovol_ob)`. Nonpositive inundation days can still reach the logarithm. The exponential uses area in m² and daily volume in m³, implicitly assigning a settling distance of 1 m. It removes sediment, organic nitrogen, and sediment-bound phosphorus from `ht1`. Nitrate and soluble phosphorus deposition terms are zero.
- **Bank velocity and retreat.** [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L84-L92) copies `wd_rto` as `sinu` and floors it at `1.05`. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L209-L234) overwrites `cov` with `1.0` and `w_yr` with `0.02`, leaves `vcr_coef` unused, and takes `e_max = max(0., w_yr * chw / 3.65)`. The divisor is part of the implemented empirical scaling. A value of `sinu` at or below `2.0` gives `vel_bend = sinu ** 0.38`. Above `2.0`, `vel_bend` is `1.3`. The calculation `vel_rch = 0.33 * vel_bend + 0.66 * vel` adds a dimensionless bend factor to velocity in m/s before dividing by `vel_cr` to form `v_vc`. The discharge response uses unscaled rating-curve bankfull discharge. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L234-L248) converts reach length from kilometres to metres, uses the full length regardless of `arc_len_fr`, and adds eroded bank material and associated nutrients to `ht1`.
- **Channel deposition.** [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L267-L271) uses `wash_bed_fr` as the deposited fraction of fresh bank erosion. The update is:

```fortran
      ch_dep%sed = sd_ch(ich)%wash_bed_fr * bank_ero%sed
      ch_dep%orgn = sd_ch(ich)%n_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%orgn
      ch_dep%sedp = sd_ch(ich)%p_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%sedp
      ht1 = ht1 - ch_dep
```

- **Bed diagnostics.** [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L273-L298) checks `chs > 1.e-6` and compares `vel` against the grain-size velocity threshold. The computed shear terms are unused. If `d50` is zero and velocity is positive, the incision expression can divide by zero. The update to add `bed_ero` to `ht1` is commented out. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L300-L322) saves daily potential incision depth and full bed mass in `ch_morph` and adds the full mass to `bsn_sedbud` after the print warm-up. [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L414-L428) reports `bed_ero%sed`, which is `wash_bed_fr` times the full bed mass, in the channel sediment budget and `deg_btm`. The separate `deg_btm_m` and `deg_bank_m` fields receive controller-local variables with zero initial values and no computed depth assigned. [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L30-L36)

| Input | How SWAT+ uses it |
| --- | --- |
| [`fp_inun_days`](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) | The trapping expression that uses the value is overwritten before any deposition. |
| [`n_dep_enr`](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) | Scales organic nitrogen removed by floodplain and fresh-bank sediment deposition. |
| [`p_dep_enr`](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) | Scales sediment-bound phosphorus removed by floodplain and fresh-bank sediment deposition. |
| [`cov_fact`](../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md) | The bank-erosion routine forces `cov` to `1.0`. |
| [`erod_fact`](../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md) | The bank-erosion routine forces `w_yr` to `0.02`. |
| [`eq_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md) | Stored as `vcr_coef` and unused in the bank and bed equations. |
| [`clay`](../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) | Clay content used to estimate bank critical velocity. |
| [`wd_rto`](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md) | Supplies channel sinuosity for the bend factor, subject to the initialization floor of `1.05`. |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth used to convert lateral retreat into eroded bank volume. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull width scales effective floodplain area, maximum bank retreat, and eroded bed volume. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length scales floodplain area and eroded bank and bed volumes. |
| [`dry_bd`](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) | Dry bulk density converts eroded bank and bed volumes to mass. |
| [`bankfull_flo`](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) | Multiplies rating-curve bankfull discharge for overbank flow. The bank retreat response uses the unscaled discharge. |
| [`arc_len_fr`](../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) | Copied into the reach record. The bank mass uses the full reach length. |
| [`wash_bed_fr`](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) | Sets the fresh-bank sediment deposition fraction and scales the reported bed-erosion mass. |
| [`d50`](../../../introduction-1/channels/hyd-sed-lte.cha/d50.md) | Median bed grain diameter sets the velocity threshold for potential incision. |
| [`bed_exp`](../../../introduction-1/channels/sed_nut.cha/bed_exp.md) | Exponent of the velocity ratio for potential incision. |

### Changes from SWAT 2009

The SWAT 2009 physics-based approach uses excess shear stress for potential bank and bed erosion, limits channel erosion by available sediment transport capacity, and assigns fine-sediment deposition to the floodplain using flow cross-sectional areas. The SWAT+ degradation reach uses smooth bank-retreat responses to velocity and discharge, a separate velocity threshold for potential bed incision, and floodplain trapping governed by effective area and overbank water volume. [SWAT 2009 theoretical documentation, §7:2.2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)

### Related literature

- Ellis, R. J. (2018). *Dynamic SedNet Component Model Reference Guide: Update 2017*. Queensland Department of Environment and Science, §5.1.2, p. 22. The floodplain trapping formulation combines settling velocity, floodplain area, and overbank discharge. The SWAT+ adaptation uses daily overbank volume with a fixed implicit settling distance. [Reference guide](https://www.publications.qld.gov.au/ckan-publications-attachments-prod/resources/99660005-afff-4b56-9639-6a9336332eec/dynamicsednet_referenceguide_2017.pdf#page=26)
- Hanson, G. J., and A. Simon (2001). *Erodibility of cohesive streambeds in the loess area of the Midwestern USA*. Hydrological Processes, 15, 23–38. The excess-shear approach cited by the SWAT 2009 manual. [References](../../references.md)
