# Potential Bed Incision

SWAT+ evaluates potential channel-bed incision whenever the bed slope exceeds $10^{-6}\,\text{m/m}$ and the peak rating-curve velocity exceeds a grain-size threshold. The calculated incision feeds channel-morphology and sediment-budget diagnostics rather than the routed suspended sediment load.

For positive median bed grain size, the critical velocity increases with the square root of grain diameter:

$$
v_{\text{cr,bed}} = (0.293\,\text{m/s}) \sqrt{\frac{d_{50}}{1\,\text{mm}}} \qquad \text{7:2.2.9}
$$

where:

- $v_{\text{cr,bed}}$ is bed critical velocity (m/s).
- $d_{50}$ is median bed grain diameter (mm).

When channel slope exceeds $10^{-6}\,\text{m/m}$ and the peak rating-curve velocity (see [Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)) exceeds $v_{\text{cr,bed}}$, potential daily incision depth and eroded bed mass are:

$$
D_{\text{bed}} = (10^{-4}\,\text{m}) \left(\frac{v}{v_{\text{cr,bed}}}\right)^{\beta} \qquad \text{7:2.2.10}
$$

where:

- $D_{\text{bed}}$ is potential daily incision depth (m).
- $v$ is rating-curve velocity at peak discharge (m/s).
- $v_{\text{cr,bed}}$ is bed critical velocity (m/s).
- $\beta$ is a dimensionless bed-erosion exponent.

When the slope or velocity condition is not met, $D_{\text{bed}} = 0$.

$$
M_{\text{bed,pot}} = D_{\text{bed}} W_{\text{bf}} L \rho_b \qquad \text{7:2.2.11}
$$

where:

- $M_{\text{bed,pot}}$ is potential eroded bed mass (t).
- $D_{\text{bed}}$ is potential daily incision depth (m).
- $W_{\text{bf}}$ is bankfull width (m).
- $L$ is reach length (m).
- $\rho_b$ is dry bulk density (t/m³).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Bed critical velocity | 7:2.2.9 | Direct. |
| Potential incision depth and mass | 7:2.2.10, 7:2.2.11 | Direct. The result is reported but not added to the routed load. |

[sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L275-L289) evaluates the slope and grain-size velocity thresholds and records potential incision depth and mass, while leaving the hydrograph addition commented out at [lines 297–298](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L297-L298).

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

Channels whose longitudinal slope is floored to `1.e-6` in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L78-L79) do not pass the strict `chs > 0.000001` check.

The full potential depth and mass are [stored in the channel morphology record and added to the stream-order and basin sediment budgets](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L311-L322).

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L417-L428) reports the fraction-scaled mass $M_{\text{bed,rep}} = f_{\text{dep}} M_{\text{bed,pot}}$ (`bed_ero%sed`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $d_{50}$ | `d50` | [d50](../../../introduction-1/channels/hyd-sed-lte.cha/d50.md) in `hyd-sed-lte.cha` (mm) |
| $v_{\text{cr,bed}}$ | `vel_cr` | Calculated (m/s) |
| $\beta$ | `bed_exp` | [bed_exp](../../../introduction-1/channels/sed_nut.cha/bed_exp.md) in `sed_nut.cha` |
| $v$ | `vel` | Interpolated at the peak flow ([Flow Rate and Velocity](../water-routing/flow-rate-and-velocity.md)) |
| $D_{\text{bed}}$ | `ebtm_m` | Calculated (m) |
| $M_{\text{bed,pot}}$ | `ebtm_t` | Calculated (t) |
| $W_{\text{bf}}$ | `chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) |
| $L$ | `chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km, converted to m) |
| $\rho_b$ | `ch_bd` | [dry_bd](../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) (t/m³) |

The bed slope that is checked against `0.000001` is [slp](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md). The reported mass is the potential mass times [wash_bed_fr](../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Zero grain size:** With `d50 = 0` the critical velocity is zero, and [`sd_channel_sediment3.f90#L281-L284`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L281-L284) divides by it when there is flow (from source reading).
* **Bed nutrient units:** [`sd_channel_sediment3.f90#L291-L294`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L291-L294) omits the division by 1000 that bank erosion applies (from source reading).
* **Incision depth is reported as zero:** The reported depth comes from a local variable that stays zero ([`sd_channel_control3.f90#L33`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L33)) instead of the calculated depth (from source reading).

</details>

### Changes from SWAT 2009

- Incision is estimated from a velocity ratio. The SWAT 2009 physically based option used excess shear stress.
- The calculated bed material is reported only. SWAT 2009 added it to the sediment load, up to the transport capacity.
- The channel depth is not updated by incision during a run.

### Related literature

- Hanson, G. J., and A. Simon. (2001). Erodibility of cohesive streambeds in the loess area of the Midwestern USA. *Hydrological Processes* 15:23–38.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:2.2.2, pp. 450–452. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=478)
