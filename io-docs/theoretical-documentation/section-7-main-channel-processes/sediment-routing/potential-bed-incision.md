# Potential Bed Incision

SWAT+ evaluates potential channel-bed incision whenever the bed slope exceeds $10^{-6}\,\text{m/m}$ and the peak rating-curve velocity exceeds a grain-size threshold. The calculated incision feeds channel-morphology and sediment-budget diagnostics rather than the routed suspended sediment load.

For positive median bed grain size, the critical velocity increases with the square root of grain diameter:

$$
v_{\text{cr,bed}} = (0.293\,\text{m/s}) \sqrt{\frac{d_{50}}{1\,\text{mm}}} \qquad \text{7:2.3.1}
$$

where $v_{\text{cr,bed}}$ is bed critical velocity ($\text{m/s}$) and $d_{50}$ is median bed grain diameter ($\text{mm}$).

When channel slope exceeds $10^{-6}\,\text{m/m}$ and the peak rating-curve velocity (see [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)) exceeds $v_{\text{cr,bed}}$, potential daily incision depth and eroded bed mass are:

$$
D_{\text{bed}} = (10^{-4}\,\text{m}) \left(\frac{v}{v_{\text{cr,bed}}}\right)^{\beta} \qquad \text{7:2.3.2}
$$

where $D_{\text{bed}}$ is potential daily incision depth ($\text{m}$), $v$ is rating-curve velocity at peak discharge ($\text{m/s}$), $v_{\text{cr,bed}}$ is bed critical velocity ($\text{m/s}$), and $\beta$ is a dimensionless bed-erosion exponent. When the slope or velocity condition is not met, $D_{\text{bed}} = 0$.

$$
M_{\text{bed,pot}} = D_{\text{bed}} W_{\text{bf}} L \rho_b \qquad \text{7:2.3.3}
$$

where:

- $M_{\text{bed,pot}}$ is potential eroded bed mass ($\text{t}$).
- $D_{\text{bed}}$ is potential daily incision depth ($\text{m}$).
- $W_{\text{bf}}$ is bankfull width ($\text{m}$).
- $L$ is reach length ($\text{m}$).
- $\rho_b$ is dry bulk density ($\text{t}/\text{m}^3$).

### Source Code Implementation

**Classification: Direct implementation of equations 7:2.3.1–7:2.3.3 (diagnostic output only).** [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L275-L289) evaluates the slope and grain-size velocity thresholds and records potential incision depth and mass, while leaving the hydrograph addition commented out at [lines 297–298](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L297-L298).

```fortran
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
```

Channels whose longitudinal slope is floored to `1.e-6` in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L78-L79) do not pass the strict `chs > 0.000001` check. The local `shear_btm_cr` and `shear_btm` terms are computed but unused, and `d50 = 0.` makes `vel_cr = 0.`, causing division by zero if `vel > 0.`. Associated bed nutrient diagnostics ([lines 291–294](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L291-L294)) omit the `/ 1000.` unit conversion applied in bank erosion.

Full potential depth and mass (`ebtm_m`, `ebtm_t`) are stored in `ch_morph` and added to the stream-order sum; only the mass is also added to `bsn_sedbud`, after the skip-year period, in [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L311-L322):

```fortran
      ch_morph(ich)%ebtm_m = ebtm_m
      ch_morph(ich)%ebtm_t = ebtm_t
      
      !! add to ordered sediment budget
      if (iord >= 1 .and. iord <= size(ch_morph_ord)) ch_morph_ord(iord) = ch_morph_ord(iord) + ch_morph(ich)

      !! basin sediment budget outputs - don't sum during skip years
      if (time%yrs > pco%nyskip) then
        bsn_sedbud%ebank_t = bsn_sedbud%ebank_t + ch_morph(ich)%ebank_t
        bsn_sedbud%ebtm_t = bsn_sedbud%ebtm_t + ch_morph(ich)%ebtm_t
        bsn_sedbud%fp_t = bsn_sedbud%fp_t + ch_morph(ich)%fp_t
      end if
```

In [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L417-L428), `ch_sed_bud%bed_ero` and `chsd_d%deg_btm` report the fraction-scaled mass $M_{\text{bed,rep}} = f_{\text{dep}} M_{\text{bed,pot}}$ (`bed_ero%sed`), while `chsd_d%deg_btm_m` receives a [controller-local variable](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L33) initialized to `0.` rather than `ch_morph(ich)%ebtm_m`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bed slope $S$ | `sd_ch(ich)%chs` | [slp](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md), checked against `0.000001` |
| Grain size $d_{50}$ and critical velocity $v_{\text{cr,bed}}$ | `d50`, `vel_cr` | [d50](../../../introduction-1/channels/hyd-sed-lte.cha/d50.md) (mm) with built-in `0.293` and exponent `0.5` |
| Velocity exponent $\beta$ | `sd_ch(ich)%bed_exp` | [bed_exp](../../../introduction-1/channels/sed_nut.cha/bed_exp.md) |
| Peak rating-curve velocity $v$ | `vel` (`rcurv%vel`) | Interpolated at `peakrate` ([Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)) |
| Potential depth $D_{\text{bed}}$ and mass $M_{\text{bed,pot}}$ | `ebtm_m`, `ebtm_t` | Zero if thresholds fail; uses built-in `0.0001` and `1000.` |
| Dimensions and density $W_{\text{bf}}$, $L$, $\rho_b$ | `chw`, `chl`, `ch_bd` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km), and [dry_bd](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) |
| Reported bed mass $M_{\text{bed,rep}}$ and fraction $f_{\text{dep}}$ | `bed_ero%sed`, `wash_bed_fr` | [wash_bed_fr](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) times `ebtm_t`; feeds `ch_sed_bud%bed_ero` and `deg_btm` |

### Changes from SWAT 2009

SWAT 2009 computed bed incision from excess shear stress and added it to the routed sediment load up to transport capacity ([SWAT 2009 Theoretical Documentation, §7:2.2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)). SWAT+ evaluates a velocity-ratio power law strictly for morphology and sediment-budget diagnostics.

### Related literature

- Hanson, G. J., and A. Simon (2001). *Erodibility of cohesive streambeds in the loess area of the Midwestern USA*. *Hydrological Processes*, 15, 23–38. Excess-shear cohesive erodibility background cited in SWAT 2009. [References](../../references.md)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute Technical Report 406, §7:2.2.2. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)
