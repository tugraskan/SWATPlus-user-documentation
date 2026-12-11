# Overbank Flow and Floodplain Deposition

When daily inflow produces a flood peak large enough to spill onto the floodplain, SWAT+ partitions a fraction of the incoming water overbank and traps a share of the incoming suspended sediment and particulate nutrients before wetland diversion or downstream routing.

Daily mean discharge smooths out the short-duration flood peaks that drive overbank spilling. SWAT+ estimates the daily peak discharge by scaling the incoming mean flow with a drainage-area factor that increases as contributing area decreases (see also [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)):

$$
Q_{\text{pk}} = k_{\text{pk}} \left[1 + 2.66\left(\frac{A_{\text{dr}}}{A_0}\right)^{-0.3}\right]\frac{V_{\text{in}}}{\Delta t} \qquad \text{7:2.1.1}
$$

where:

- $Q_{\text{pk}}$ is estimated peak discharge ($\text{m}^3/\text{s}$).
- $k_{\text{pk}}$ is the dimensionless peak-flow multiplier.
- $A_{\text{dr}}$ is contributing drainage area ($\text{km}^2$).
- $A_0$ is the reference drainage area ($1\,\text{km}^2$).
- $V_{\text{in}}$ is incoming daily water volume before direct channel rainfall ($\text{m}^3$).
- $\Delta t$ is the length of one day ($86{,}400\,\text{s}$).

The fraction of flow entering the floodplain follows a smooth cubic curve against an adjusted bankfull discharge, reaching $0.4$ at adjusted bankfull flow and approaching an upper bound of $0.8$:

$$
f_{\text{ob}} = 0.8\,\frac{Q_{\text{pk}}^3}{Q_{\text{pk}}^3 + Q_{\text{bf,adj}}^3} \qquad \text{7:2.1.2}
$$

where $f_{\text{ob}}$ is the dimensionless overbank flow fraction, $Q_{\text{pk}}$ is estimated peak discharge ($\text{m}^3/\text{s}$), and $Q_{\text{bf,adj}}$ is the rating-curve bankfull discharge scaled by a dimensionless multiplier ($\text{m}^3/\text{s}$).

Floodplain deposition activates when $f_{\text{ob}} > 0.05$. On those days, overbank volume is drawn from the inflow volume after direct channel rainfall is added:

$$
V_{\text{ob}} = f_{\text{ob}} V_{\text{rain}} \qquad \text{7:2.1.3}
$$

where $V_{\text{ob}}$ is daily overbank water volume ($\text{m}^3$), $f_{\text{ob}}$ is the dimensionless overbank fraction, and $V_{\text{rain}}$ is incoming water volume including direct channel rainfall ($\text{m}^3$).

Trap efficiency uses an exponential settling relation over an effective floodplain area equal to five channel widths along the full reach length ($A_{\text{fp}} = 5 W_{\text{bf}} L$):

$$
\eta_{\text{fp}} = 1 - \exp\!\left(-\frac{\ell_0 A_{\text{fp}}}{V_{\text{ob}}}\right) \qquad \text{7:2.1.4}
$$

where $\eta_{\text{fp}}$ is dimensionless trap efficiency, $\ell_0$ is an implicit daily settling distance ($1\,\text{m}$), $A_{\text{fp}}$ is effective floodplain area ($\text{m}^2$), and $V_{\text{ob}}$ is daily overbank water volume ($\text{m}^3$).

Floodplain sediment and particulate nutrient loads are proportional to the overbank fraction and trap efficiency:

$$
M_{\text{fp}} = \eta_{\text{fp}} f_{\text{ob}} M_{\text{in}} \qquad \text{7:2.1.5}
$$

where $M_{\text{fp}}$ is sediment deposited on the floodplain ($\text{t}$), $\eta_{\text{fp}}$ is dimensionless trap efficiency, $f_{\text{ob}}$ is the dimensionless overbank fraction, and $M_{\text{in}}$ is incoming suspended sediment mass ($\text{t}$).

$$
M_{\text{fp},j} = \eta_{\text{fp}} f_{\text{ob}} E_j M_{\text{in},j} \qquad \text{7:2.1.6}
$$

where:

- $M_{\text{fp},j}$ is deposited floodplain mass of constituent $j$ (organic nitrogen or sediment-bound phosphorus) ($\text{kg}$).
- $\eta_{\text{fp}}$ is dimensionless trap efficiency.
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $E_j$ is the dimensionless deposition enrichment ratio for constituent $j$.
- $M_{\text{in},j}$ is incoming mass of constituent $j$ ($\text{kg}$).

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 7:2.1.1 Peak daily discharge | Direct calculation when incoming water exceeds `1.e-6` m³. |
| 7:2.1.2–7:2.1.3 Overbank flow fraction & volume | Direct Hill-style cubic fraction with `[0, 1]` bounds; overwrites preliminary logistic and mean-flow estimates in the same block. |
| 7:2.1.4 Floodplain trap efficiency | Adapted SedNet exponential using daily volume and an implicit 1 m settling distance; overwrites an earlier logarithmic estimate using `fp_inun_days`. |
| 7:2.1.5–7:2.1.6 Sediment and nutrient deposition | Direct removal of sediment, organic N, and sediment-bound P from `ht1`; nitrate and soluble P terms are set to zero. |

**Peak discharge and velocity — direct.** [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L84-L93) estimates `peakrate` from pre-rainfall inflow and interpolates the rating curve at that peak before [adding direct channel rainfall](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L99-L106):

```fortran
      !! peak daily flow rate - m3/s using the Fuller and Peck (1974) equation for peak to mean flow ratio
      pk_rto = sd_ch(ich)%pk_rto * (1. + 2.66 * (ob(icmd)%area_ha / 100.) ** (-.3))
      peakrate = pk_rto * ht1%flo / 86400.     !m3/s

      !! interpolate rating curve using peak rate
      call rcurv_interp_flo (ich, peakrate)
      
      !! channel velocity from the interpolated rating curve
      !! (rating-curve vel avoids the unrealistically high velocities at low flow from continuity Q/A)
      vel = rcurv%vel
```

**Overbank fraction and volume — direct, overwriting preliminary estimates.** After [computing adjusted bankfull flow](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L109-L122) (`bf_flow = sd_ch(ich)%bankfull_flo * ch_rcurv(ich)%elev(2)%flo_rate`), [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L131-L138) replaces those preliminary logistic and mean-flow expressions with the clipped cubic fraction and sets `flovol_ob` when `fr_ob > 0.05`:

```fortran
      q_coef = 0.8
      fr_ob = q_coef * (peakrate ** 3. / (peakrate ** 3. + bf_flow ** 3.))
        fr_ob = Min (1., fr_ob)
        fr_ob = Max (0., fr_ob)
      
      !if (flovol_ob < 0.05 * ht1%flo) flovol_ob = 0.
      if (fr_ob > 0.05) then
        flovol_ob = fr_ob * ht1%flo
```

Because [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L97-L98) sets `bankfull_flo = 0.` when `<= 1.e-6`, `bf_flow` can be zero (a division-by-zero hazard in the overwritten line `q_q1 = peakrate / bf_flow` at [line 111](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L111)), and deposition can still activate below adjusted bankfull flow whenever `fr_ob > 0.05`.

**Floodplain trapping — adapted exponential.** Inside the overbank branch, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L141-L145) computes and clamps `0.05 * log(sd_ch(ich)%fp_inun_days) + 0.1` (without guarding nonpositive `fp_inun_days`), computes `fp_m2 = 5. * sd_ch(ich)%chw * sd_ch(ich)%chl * 1000.`, and immediately overwrites `trap_eff` before deducting deposited loads at [lines 151–162](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L151-L162):

```fortran
        trap_eff = 1. - exp (-fp_m2 / flovol_ob)   ! rcurv%vol_fp
        
        fp_dep%sed = trap_eff * fr_ob * ht1%sed   ! * trap_adj
        !! deposit Particulate P and N in the floodplain
        fp_dep%orgn = trap_eff * fr_ob * sd_ch(ich)%n_dep_enr * ht1%orgn
        fp_dep%sedp = trap_eff * fr_ob * sd_ch(ich)%p_dep_enr * ht1%sedp
        !! trap nitrate and sol P in flood plain - when not simulating flood plain interactions?
        fp_dep%no3 = 0.         !trap_eff * ht1%no3
        fp_dep%solp = 0.        !trap_eff * ht1%solp
        
        !! subtract flood plain deposition from channel outflow
        ht1 = ht1 - fp_dep
```

Connected wetlands can receive part of the remaining load before downstream routing; see [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md). Morphology reporting also records `fp_t` and `fp_mm` (assuming a bulk density of 1 t/m³) at [lines 302–304](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L302-L304).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Inflow volumes $V_{\text{in}}$, $V_{\text{rain}}$ | `ht1%flo` before and after `precip` | Incoming daily hydrograph and direct channel rainfall |
| Drainage area $A_{\text{dr}}$ and reference $A_0$ | `ob(icmd)%area_ha / 100.` | Channel object drainage area in ha converted to km², relative to 1 km² |
| Peak multiplier $k_{\text{pk}}$ and peak flow $Q_{\text{pk}}$ | `sd_ch(ich)%pk_rto`, `peakrate` | [pk_rto](../../../introduction-1/channels/sed_nut.cha/pk_rto.md), built-in area factor `1. + 2.66 * area**(-.3)`, and `86400.` s/d |
| Adjusted bankfull flow $Q_{\text{bf,adj}}$ | `bf_flow` | Bankfull rating-curve flow times [bankfull_flo](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) |
| Overbank fraction $f_{\text{ob}}$ and volume $V_{\text{ob}}$ | `fr_ob`, `flovol_ob` | Built-in cubic curve (`0.8` ceiling, `[0, 1]` bounds); active above `0.05` |
| Effective floodplain area $A_{\text{fp}}$ and $\ell_0$ | `fp_m2`, implicit `1.` m | `5. * chw * chl * 1000.` from [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) and [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) |
| Trap efficiency $\eta_{\text{fp}}$ | `trap_eff` | Built-in exponential; overwrites preliminary log term using [fp_inun_days](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) |
| Incoming loads $M_{\text{in}}$, $M_{\text{in},j}$ | `ht1%sed`, `ht1%orgn`, `ht1%sedp` | Incoming sediment (t) and organic N or sediment-bound P (kg) |
| Nutrient enrichment $E_j$ | `n_dep_enr`, `p_dep_enr` | [n_dep_enr](../../../introduction-1/channels/sed_nut.cha/n_dep_enr.md) and [p_dep_enr](../../../introduction-1/channels/sed_nut.cha/p_dep_enr.md) |
| Floodplain deposition $M_{\text{fp}}$, $M_{\text{fp},j}$ | `fp_dep%sed`, `fp_dep%orgn`, `fp_dep%sedp` | Removed from `ht1` (`fp_dep%no3 = 0.`, `fp_dep%solp = 0.`) |

### Changes from SWAT 2009

SWAT 2009 partitioned fine-sediment floodplain deposition by flow cross-sectional area ([SWAT 2009 Theoretical Documentation, §7:2.2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)). SWAT+ introduces the cubic overbank fraction and an exponential floodplain trap efficiency based on effective floodplain area and daily overbank water volume.

### Related literature

- Ellis, R. J. (2018). *Dynamic SedNet Component Model Reference Guide: Update 2017*. Queensland Department of Environment and Science, §5.1.2, p. 22. Presents the settling-velocity floodplain trapping relation adapted here with daily overbank volume and an implicit 1 m settling distance. [Reference guide](https://www.publications.qld.gov.au/ckan-publications-attachments-prod/resources/99660005-afff-4b56-9639-6a9336332eec/dynamicsednet_referenceguide_2017.pdf#page=26)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute Technical Report 406, §7:2.2. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=475)
