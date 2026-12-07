# Bank, Bed Erosion, and Floodplain Deposition

Channel sediment evolution in a daily reach step combines three distinct morphological mechanisms: overbank floodplain trapping, cohesive channel bank retreat, and non-cohesive bed incision.

#### Overbank Floodplain Deposition

When overbank flow fraction $f_{\text{ob}} > 0.05$, overbank water volume $V_{\text{ob}} = f_{\text{ob}} \, V_{\text{in}}$ enters an effective floodplain surface area $A_{\text{fp}} = 5 \, W_{\text{ch}} \, L$ ($\text{m}^2$, with $L$ in $\text{m}$). Floodplain sediment trap efficiency $\eta_{\text{fp}}$ increases exponentially with floodplain area per unit overbank volume:

$$\eta_{\text{fp}} = 1 - \exp\left(-\frac{A_{\text{fp}}}{V_{\text{ob}}}\right)$$

where $\eta_{\text{fp}}$ is floodplain trap efficiency (dimensionless), $A_{\text{fp}}$ is effective floodplain area ($\text{m}^2$), and $V_{\text{ob}}$ is daily overbank flow volume ($\text{m}^3$).

Deposited floodplain sediment, organic nitrogen, and sediment-bound phosphorus are:

$$M_{\text{sed,fp}} = \eta_{\text{fp}} \, f_{\text{ob}} \, M_{\text{sed,in}}$$

$$M_{\text{orgN,fp}} = \eta_{\text{fp}} \, f_{\text{ob}} \, E_N \, M_{\text{orgN,in}}$$

$$M_{\text{sedP,fp}} = \eta_{\text{fp}} \, f_{\text{ob}} \, E_P \, M_{\text{sedP,in}}$$

where $E_N$ and $E_P$ are nitrogen and phosphorus deposition enrichment ratios, and $M_{\text{sed,in}}$, $M_{\text{orgN,in}}$, and $M_{\text{sedP,in}}$ are incoming loads before wetland diversion.

#### Cohesive Bank Erosion and In-Channel Deposition

Bank retreat requires overcoming cohesive critical velocity, weighted by vegetation cover and clay content:

$$v_{\text{cr,bank}} = 0.8 \, f_{\text{veg}} \, \left[0.87 \exp\left(0.0202 \, \text{clay}\right)\right]$$

where $v_{\text{cr,bank}}$ is bank critical velocity ($\text{m/s}$), $f_{\text{veg}}$ is vegetative cover protection factor, and $\text{clay}$ is bank clay content ($\%$).

Channel sinuosity amplifies effective bend velocity relative to mean reach velocity:

$$v_{\text{rch}} = 0.33 \, \min\left(1.3, \; S_{\text{sin}}^{0.38}\right) + 0.66 \, v_c$$

where $v_{\text{rch}}$ is effective reach velocity ($\text{m/s}$), $S_{\text{sin}}$ is sinuosity ($\text{m/m}$), and $v_c$ is mean cross-sectional velocity ($\text{m/s}$).

Daily lateral bank erosion depth $E_{\text{bank}}$ ($\text{m/d}$) and mass $M_{\text{sed,bank}}$ ($\text{t/d}$) are computed as the product of a maximum daily lateral rate and logistic velocity and discharge triggers:

$$E_{\text{bank}} = \max\left(0, \; \frac{w_{\text{yr}} \, W_{\text{ch}}}{3.65}\right) \cdot \frac{1}{1 + \exp\left[-2\left(\frac{v_{\text{rch}}}{v_{\text{cr,bank}}} - 1\right)\right]} \cdot \frac{1}{1 + \exp\left[-20\left(\frac{q_{\text{pk}}}{0.6 \, Q_{\text{bf}}} - 1\right)\right]}$$

$$M_{\text{sed,bank}} = E_{\text{bank}} \, D_{\text{ch}} \, \rho_b \, L$$

where:
- $w_{\text{yr}}$ is annual fractional channel widening rate
- $W_{\text{ch}}$, $D_{\text{ch}}$, and $L$ are channel width, bankfull depth, and length ($\text{m}$)
- $\rho_b$ is bank dry bulk density ($\text{t/m}^3$)
- $q_{\text{pk}}$ is daily peak discharge ($\text{m}^3/\text{s}$) and $Q_{\text{bf}}$ is bankfull discharge ($\text{m}^3/\text{s}$)

A fraction $f_{\text{wb}}$ of eroded bank sediment is immediately redeposited within the channel along with enriched organic N and P:

$$M_{\text{sed,dep}} = f_{\text{wb}} \, M_{\text{sed,bank}}$$

#### Non-Cohesive Bed Incision

For non-cohesive channel beds on sloping reaches, critical bed velocity scales with median grain diameter $d_{50}$ ($\text{mm}$), and potential bed incision depth $E_{\text{btm}}$ ($\text{m/d}$) increases as a power law when $v_c > v_{\text{cr,bed}}$:

$$v_{\text{cr,bed}} = 0.293 \, d_{50}^{0.5}$$

$$E_{\text{btm}} = 10^{-4} \left(\frac{v_c}{v_{\text{cr,bed}}}\right)^{\beta_{\text{bed}}}$$

where $v_{\text{cr,bed}}$ is critical bed velocity ($\text{m/s}$), $d_{50}$ is median particle diameter ($\text{mm}$), $E_{\text{btm}}$ is bed erosion depth ($\text{m/d}$), and $\beta_{\text{bed}}$ is the bed erosion exponent.

### Source Code Implementation

All morphological equations are implemented in [`sd_channel_sediment3.f90#L131-L320`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L131-L320). Several hardwired overrides and inactive blocks in `43ce5456` must be understood when interpreting inputs:
- **Commented-out legacy overrides ([`sd_channel_sediment3.f90#L76-L79`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L76-L79)):** Hardcoded resets of `bankfull_flo`, `fp_inun_days`, `d50`, and `bed_exp` are disabled in `43ce5456`.
- **`fp_inun_days` still ignored ([`sd_channel_sediment3.f90#L141-L151`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L141-L151)):** Line 151 overwrites the logarithmic `fp_inun_days` equation on line 141 with `1. - exp(-fp_m2 / flovol_ob)`.
- **Bank cover and widening rate overwritten ([`sd_channel_sediment3.f90#L210-L226`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L210-L226)):** Line 210 (`vcr_coef` / `eq_slp`) is commented out; **line 213 forces `sd_ch(ich)%cov = 1.0`** (overwriting `cov_fact`), and **line 226 forces `sd_ch(ich)%w_yr = 0.02`** (overwriting `erod_fact`).
- **Sinuosity in bank erosion ([`sd_channel_sediment3.f90#L217-L222`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L217-L222)):** `sd_ch(ich)%sinu` (floored at `1.05` in [`sd_hydsed_init.f90#L86-L87`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L86-L87)) sets `vel_bend = sinu ** 0.38` (capped at `1.3` for `sinu > 2.0`) and `vel_rch = 0.33 * vel_bend + 0.66 * vel` (mixing dimensionless `vel_bend` with `vel` in `m/s`, tracked in `MODEL_ISSUES.md`).
- **`arc_len_fr` unused ([`sd_channel_sediment3.f90#L237`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L237)):** `ebank_t` applies bank erosion over the entire reach length `chl * 1000.` without multiplying by `arc_len_fr`.
- **`wash_bed_fr` acts as bank-erosion deposition fraction ([`sd_channel_sediment3.f90#L268-L270`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L268-L270)):** `ch_dep%sed = wash_bed_fr * bank_ero%sed` removes a fraction of freshly eroded bank sediment from `ht1`.
- **Bed erosion not routed downstream ([`sd_channel_sediment3.f90#L275-L298`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L275-L298)):** Although `ebtm_m` and `ebtm_t` are saved to `ch_morph` and `bsn_sedbud` ([`sd_channel_sediment3.f90#L311-L320`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L311-L320)) and `bed_ero%sed = wash_bed_fr * ebtm_t` (`#L289`) is saved to `ch_sed_bud(isdch)%bed_ero` and `chsd_d(isdch)%deg_btm` ([`sd_channel_control3.f90#L417`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L417), [`#L421`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L421)), `ht1 = ht1 + bed_ero` on lines 297–298 is commented out, so bed incision does not enter suspended sediment transport.

```fortran
      !sd_ch(ich)%vcr_coef = 1.
      
      !! new critical velocity function from Peter 10-26-2026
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
      
      !! calculate associated nutrients
      bank_ero%orgn = bank_ero%sed * sd_ch(ich)%n_conc / 1000.
      bank_ero%sedp = (1. - sd_ch(ich)%p_bio) * bank_ero%sed * sd_ch(ich)%p_conc / 1000.
      bank_ero%no3 = 0.
      bank_ero%solp = sd_ch(ich)%p_bio * bank_ero%sed * sd_ch(ich)%p_conc / 1000.
      bank_ero%no2 = 0.
      rto = bank_ero%flo / ht1%flo
      ob(icmd)%tsin(:) = (1. - rto) * ob(icmd)%tsin(:)
      ht1 = ht1 + bank_ero
```

```fortran
      ch_dep%sed = sd_ch(ich)%wash_bed_fr * bank_ero%sed
      ch_dep%orgn = sd_ch(ich)%n_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%orgn
      ch_dep%sedp = sd_ch(ich)%p_dep_enr * sd_ch(ich)%wash_bed_fr * bank_ero%sedp
      ht1 = ht1 - ch_dep
      
      !! calculate bed erosion
      !! no downcutting below equilibrium slope
      if (sd_ch(ich)%chs > 0.000001) then
        !! calc critical shear and shear on bottom of channel
        shear_btm_cr = sd_ch(ich)%d50
        shear_btm = 9800. * rcurv%dep * sd_ch(ich)%chs   !! Pa = N/m^2 * m * m/m
        !! critical shear function of d50
        !sd_ch(ich)%d50 = 5.   !!jga
        vel_cr = 0.293 * (sd_ch(ich)%d50) ** 0.5
        if (vel > vel_cr) then
          !! bed erosion m/yr
          ebtm_m = 0.0001 * (vel / vel_cr) ** sd_ch(ich)%bed_exp
        end if
        !! calc mass of sediment eroded -> t = m * width (m) * length (km) * 1000 m/km * bd (t/m3)
        ebtm_t = 1000. * ebtm_m * sd_ch(ich)%chw * sd_ch(ich)%chl * sd_ch(ich)%ch_bd
      end if
      bed_ero%sed = sd_ch(ich)%wash_bed_fr * ebtm_t
      !! calculate associated nutrients
      bed_ero%orgn = bed_ero%sed * sd_ch(ich)%n_conc
      bed_ero%sedp = (1. - sd_ch(ich)%p_bio) * bed_ero%sed * sd_ch(ich)%p_conc
      bed_ero%no3 = 0.
      bed_ero%solp = sd_ch(ich)%p_bio * bed_ero%sed * sd_ch(ich)%p_conc
      bed_ero%no2 = 0.
      rto = bed_ero%flo / ht1%flo
      !ob(icmd)%tsin(:) = (1. - rto) * ob(icmd)%tsin(:)
      !ht1 = ht1 + bed_ero
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`fp_inun_days`](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) | Ignored: `trap_eff` on line 141 is overwritten on line 151 |
| [`n_dep_enr`](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) | Enriches organic N in both floodplain (`fp_dep`) and channel (`ch_dep`) deposition |
| [`p_dep_enr`](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) | Enriches particulate P in both floodplain (`fp_dep`) and channel (`ch_dep`) deposition |
| [`cov_fact`](../../../introduction-1/channels/hyd-sed-lte.cha/cov_fact.md) | **Overwritten** to `1.0` on line 213 of `sd_channel_sediment3` |
| [`erod_fact`](../../../introduction-1/channels/hyd-sed-lte.cha/erod_fact.md) | **Overwritten** to `0.02` on line 226 of `sd_channel_sediment3` |
| [`eq_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/eq_slp.md) | Unused (`vcr_coef` on line 210 is commented out) |
| [`clay`](../../../introduction-1/channels/hyd-sed-lte.cha/clay.md) | Controls cohesive bank critical velocity via $0.87 e^{0.0202 \cdot \text{clay}}$ |
| [`wd_rto`](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md) | Actually reads channel sinuosity (`sinu`, floored at `1.05`); computes `vel_bend = sinu ** 0.38` (capped at `1.3` when `sinu > 2.0`) and `vel_rch = 0.33 * vel_bend + 0.66 * vel` in `ebank_m` ([`sd_channel_sediment3.f90#L217-L222`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L217-L222)) |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth $D_{\text{ch}}$ multiplying `ebank_m` to give bank cross-sectional area |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Channel width scaling maximum lateral bank erosion and bed incision area |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ converting erosion rates to daily total tonnage |
| [`dry_bd`](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) | Bulk density $\rho_b$ ($\text{t/m}^3$) converting eroded volume to mass |
| [`bankfull_flo`](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) | Scales bankfull discharge in overbank `fr_ob` (`#L109`); bank erosion `q_q1` (`#L231`) uses unscaled `ch_rcurv(ich)%elev(2)%flo_rate` directly |
| [`arc_len_fr`](../../../introduction-1/channels/sed_nut.cha/arc_len_fr.md) | Unused in `43ce5456` (`ebank_t` applies over full reach length) |
| [`wash_bed_fr`](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) | Scales bank-erosion channel deposition (`ch_dep`) and diagnostic `bed_ero` |
| [`d50`](../../../introduction-1/channels/hyd-sed-lte.cha/d50.md) | Computes non-cohesive bed critical velocity $v_{\text{cr,bed}} = 0.293 d_{50}^{0.5}$ |
| [`bed_exp`](../../../introduction-1/channels/sed_nut.cha/bed_exp.md) | Exponent on $(v_c / v_{\text{cr,bed}})$ for diagnostic `ebtm_m` (not routed downstream) |
