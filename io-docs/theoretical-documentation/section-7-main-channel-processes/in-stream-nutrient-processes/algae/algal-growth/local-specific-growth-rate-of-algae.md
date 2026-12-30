# Local Specific Growth Rate of Algae

The local specific growth rate of algae is a function of the availability of required nutrients, light, and temperature. SWAT+ first calculates the growth rate at 20 °C and then adjusts it for water temperature. The user has three options for calculating the impact of nutrients and light on growth: multiplicative, limiting nutrient, and harmonic mean.

The multiplicative option multiplies the growth factors for light, nitrogen, and phosphorus together to determine their net effect on the local algal growth rate. This option has its biological basis in the multiplicative effects of enzymatic processes involved in photosynthesis:

$$
\mu_{a,20} = \mu_{\max} \cdot FL \cdot FN \cdot FP \qquad \text{7:3.1.3}
$$

where:

- $\mu_{a,20}$ is the local specific algal growth rate at 20 °C (day⁻¹ or hr⁻¹).
- $\mu_{\max}$ is the maximum specific algal growth rate, specified by the user (day⁻¹ or hr⁻¹).
- $FL$ is the algal growth attenuation factor for light.
- $FN$ is the algal growth limitation factor for nitrogen.
- $FP$ is the algal growth limitation factor for phosphorus.

The limiting nutrient option calculates the local algal growth rate as limited by light and the most limiting nutrient. This approach is based on Liebig's law of the minimum, which states that growth is limited by the resource in shortest supply:

$$
\mu_{a,20} = \mu_{\max} \cdot FL \cdot \min(FN, FP) \qquad \text{7:3.1.4}
$$

where:

- $\mu_{a,20}$ is the local specific algal growth rate at 20 °C (day⁻¹ or hr⁻¹).
- $\mu_{\max}$ is the maximum specific algal growth rate, specified by the user (day⁻¹ or hr⁻¹).
- $FL$ is the algal growth attenuation factor for light.
- $FN$ is the algal growth limitation factor for nitrogen.
- $FP$ is the algal growth limitation factor for phosphorus.

The harmonic mean is mathematically analogous to the total resistance of two resistors in parallel and can be considered a compromise between the two options above. The algal growth rate is controlled by a multiplicative relation between light and nutrients, while the interaction between nutrients is represented by a harmonic mean:

$$
\mu_{a,20} = \mu_{\max} \cdot FL \cdot \frac{2}{\left(\frac{1}{FN} + \frac{1}{FP}\right)} \qquad \text{7:3.1.5}
$$

where:

- $\mu_{a,20}$ is the local specific algal growth rate at 20 °C (day⁻¹ or hr⁻¹).
- $\mu_{\max}$ is the maximum specific algal growth rate, specified by the user (day⁻¹ or hr⁻¹).
- $FL$ is the algal growth attenuation factor for light.
- $FN$ is the algal growth limitation factor for nitrogen.
- $FP$ is the algal growth limitation factor for phosphorus.

### Algal Growth Limiting Factor for Light

A number of mathematical relationships between photosynthesis and light have been developed. All relationships show an increase in photosynthetic rate with increasing light intensity up to a maximum or saturation value. The algal growth limiting factor for light is based on a Monod half-saturation relation. At a given depth it is:

$$
FL_z = \frac{I_{\text{phosyn},z}}{K_L + I_{\text{phosyn},z}} \qquad \text{7:3.1.6}
$$

where:

- $FL_z$ is the algal growth attenuation factor for light at depth $z$.
- $I_{\text{phosyn},z}$ is the photosynthetically active light intensity at depth $z$ below the water surface (MJ/(m²·hr)).
- $K_L$ is the half-saturation coefficient for light, the intensity at which growth is half the maximum rate (MJ/(m²·hr)).

Photosynthetically active light is radiation with a wavelength between 400 and 700 nm. Photosynthesis is assumed to occur throughout the depth of the water column. The variation in light intensity with depth follows Beer's law:

$$
I_{\text{phosyn},z} = I_{\text{phosyn},\text{hr}} \exp(-k_l \cdot z) \qquad \text{7:3.1.7}
$$

where:

- $I_{\text{phosyn},z}$ is the light intensity at depth $z$ (MJ/(m²·hr)).
- $I_{\text{phosyn},\text{hr}}$ is the photosynthetically active solar radiation reaching the water surface (MJ/(m²·hr)).
- $k_l$ is the light extinction coefficient (m⁻¹).
- $z$ is the depth from the water surface (m).

Integrating these two relations over the depth of flow and averaging over the diurnal cycle gives the daily light factor:

$$
FL = 0.92 \cdot fr_{\text{DL}} \cdot \left(\frac{1}{k_l \cdot \text{depth}}\right) \cdot \ln\left[\frac{K_L + \overline{I}_{\text{phosyn},\text{hr}}}{K_L + \overline{I}_{\text{phosyn},\text{hr}} \exp(-k_l \cdot \text{depth})}\right] \qquad \text{7:3.1.10}
$$

where:

- $FL$ is the algal growth attenuation factor for light for the water column.
- $fr_{\text{DL}}$ is the fraction of daylight hours.
- $\overline{I}_{\text{phosyn},\text{hr}}$ is the daylight average photosynthetically active light intensity (MJ/(m²·hr)).
- $K_L$ is the half-saturation coefficient for light (MJ/(m²·hr)).
- $k_l$ is the light extinction coefficient (m⁻¹).
- $\text{depth}$ is the depth of water in the channel (m).

The fraction of daylight hours is:

$$
fr_{\text{DL}} = \frac{T_{\text{DL}}}{24} \qquad \text{7:3.1.11}
$$

where:

- $fr_{\text{DL}}$ is the fraction of daylight hours.
- $T_{\text{DL}}$ is the daylength (hr).

The daylight average light intensity is:

$$
\overline{I}_{\text{phosyn},\text{hr}} = \frac{fr_{\text{phosyn}} \cdot H_{\text{day}}}{T_{\text{DL}}} \qquad \text{7:3.1.12}
$$

where:

- $\overline{I}_{\text{phosyn},\text{hr}}$ is the daylight average light intensity (MJ/(m²·hr)).
- $fr_{\text{phosyn}}$ is the fraction of solar radiation that is photosynthetically active.
- $H_{\text{day}}$ is the solar radiation reaching the water surface in the day (MJ/m²).
- $T_{\text{DL}}$ is the daylength (hr).

Calculations of solar radiation and daylength are reviewed in Chapter 1:1. The light extinction coefficient is a function of the algal density:

$$
k_l = k_{l,0} + k_{l,1} \cdot \alpha_0 \cdot \text{algae} + k_{l,2} \cdot (\alpha_0 \cdot \text{algae})^{2/3} \qquad \text{7:3.1.13}
$$

where:

- $k_l$ is the light extinction coefficient (m⁻¹).
- $k_{l,0}$ is the non-algal portion of the coefficient (m⁻¹).
- $k_{l,1}$ is the linear algal self-shading coefficient (m⁻¹ (μg chla/L)⁻¹).
- $k_{l,2}$ is the nonlinear algal self-shading coefficient (m⁻¹ (μg chla/L)^(-2/3)).
- $\alpha_0$ is the ratio of chlorophyll $a$ to algal biomass (μg chla/mg alg).
- $\text{algae}$ is the algal biomass concentration (mg alg/L).

When both self-shading coefficients are zero, no algal self-shading is simulated; a linear coefficient alone gives linear self-shading, and both together give nonlinear self-shading. The Riley equation (Bowie et al., 1985) uses a linear coefficient of 0.0088 and a nonlinear coefficient of 0.054.

### Algal Growth Limiting Factor for Nutrients

The algal growth limiting factor for nitrogen is a Monod expression, assuming algae use both ammonium and nitrate as inorganic nitrogen:

$$
FN = \frac{(C_{\text{NO3}} + C_{\text{NH4}})}{(C_{\text{NO3}} + C_{\text{NH4}}) + K_N} \qquad \text{7:3.1.14}
$$

where:

- $FN$ is the algal growth limitation factor for nitrogen.
- $C_{\text{NO3}}$ is the concentration of nitrate in the reach (mg N/L).
- $C_{\text{NH4}}$ is the concentration of ammonium in the reach (mg N/L).
- $K_N$ is the half-saturation constant for nitrogen (mg N/L).

The algal growth limiting factor for phosphorus is also a Monod expression:

$$
FP = \frac{C_{\text{solP}}}{C_{\text{solP}} + K_P} \qquad \text{7:3.1.15}
$$

where:

- $FP$ is the algal growth limitation factor for phosphorus.
- $C_{\text{solP}}$ is the concentration of dissolved phosphorus in the reach (mg P/L).
- $K_P$ is the half-saturation constant for phosphorus (mg P/L).

Typical values range from 0.01 to 0.30 mg N/L for $K_N$ and from 0.001 to 0.05 mg P/L for $K_P$. Once the growth rate at 20 °C is calculated, it is adjusted for water temperature:

$$
\mu_a = \mu_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.16}
$$

where:

- $\mu_a$ is the local specific growth rate of algae (day⁻¹ or hr⁻¹).
- $\mu_{a,20}$ is the local specific growth rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Growth options | 7:3.1.3–7:3.1.5 | Direct. |
| Light limitation at depth | 7:3.1.6, 7:3.1.7 | Basis of the daily factor; not evaluated separately. |
| Daily light factor | 7:3.1.10–7:3.1.12 | Transformed; see known implementation issues below. |
| Light extinction | 7:3.1.13 | Transformed; see known implementation issues below. |
| Nitrogen limitation | 7:3.1.14 | Transformed; see known implementation issues below. |
| Phosphorus limitation | 7:3.1.15 | Direct. |
| Temperature adjustment | 7:3.1.16 | Direct, applied where the rate is used. |

First, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes available inorganic nitrogen `cinn` by summing channel storage `ch_stor(jrch)%nh3 + ch_stor(jrch)%no3`:

[ch_watqual4.f90#L137](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L137)

```fortran
        cinn = ch_stor(jrch)%nh3 + ch_stor(jrch)%no3
```

Next, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates light extinction `lambda` (Equation 7:3.1.13), nutrient Monod factors `fnn` and `fpp` (Equations 7:3.1.14–7:3.1.15), daily light intensity `algi` and light attenuation `fll` (Equations 7:3.1.10–7:3.1.12, with `algi = 0.00001` when `daylth <= 0.`), and `gra` via `select case (ch_nut(jnut)%igropt)` (Equations 7:3.1.3–7:3.1.5) whenever `algcon < 5000.`:

[ch_watqual4.f90#L162-L208](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L162-L208)

```fortran
        if (ch_nut(jnut)%ai0 * algcon > 1.e-6) then
          lambda = ch_nut(jnut)%lambda0 + (ch_nut(jnut)%lambda1 * ch_nut(jnut)%ai0 * algcon)   &
              + ch_nut(jnut)%lambda2 * (ch_nut(jnut)%ai0 * algcon) ** (.66667)
        else
          lambda = ch_nut(jnut)%lambda0
        endif

        if (lambda > ch_nut(jnut)%lambda0) lambda = ch_nut(jnut)%lambda0
        !! calculate algal growth limitation factors for nitrogen
        !! and phosphorus QUAL2E equations III-13 & III-14
        fnn = cinn / (cinn + ch_nut(jnut)%k_n)
        fpp = ht3%solp / (ht3%solp + ch_nut(jnut)%k_p)

        !! calculate daylight average, photosynthetically active, light intensity QUAL2E equation III-8
        !! Light Averaging Option # 2
        iwgn = wst(iwst)%wco%wgn
        if (wgn_pms(iwgn)%daylth > 0.) then
          algi = wst(iwst)%weat%solrad * ch_nut(jnut)%tfact /  wgn_pms(iwgn)%daylth
        else
          algi = 0.00001
        end if

        !! calculate growth attenuation factor for light, based on
        !! daylight average light intensity QUAL2E equation III-7b
        fl_1 = (1. / (lambda * rchdep)) * Log((ch_nut(jnut)%k_l + algi) /     &
                (ch_nut(jnut)%k_l + algi *  (Exp(-lambda * rchdep))))
        fll = 0.92 * (wgn_pms(iwgn)%daylth / 24.) * fl_1

        !! calculate local algal growth rate
        gra = 0.
        if (algcon < 5000.) then
          select case (ch_nut(jnut)%igropt)
          case (1)
            !! multiplicative QUAL2E equation III-3a
            gra = ch_nut(jnut)%mumax * fll * fnn * fpp
          case (2)
            !! limiting nutrient QUAL2E equation III-3b
            gra = ch_nut(jnut)%mumax * fll * Min(fnn, fpp)
          case (3)
            !! harmonic mean QUAL2E equation III-3c
            if (fnn > 1.e-6 .and. fpp > 1.e-6) then
              gra = ch_nut(jnut)%mumax * fll * 2. / ((1. / fnn) + (1. / fpp))
            else
              gra = 0.
            endif
          end select
        end if
```

[ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90) converts `k_l` from input units `kJ/(m^2*min)` to `MJ/(m^2*hr)` (`* 1.e-3 * 60.`) and divides `mumax` and `rhoq` unconditionally by `real(time%step)`:

[ch_read_nut.f90#L82-L88](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L82-L88)

```fortran
!! convert units on k_l:read in as kJ/(m2*min), use as MJ/(m2*hr)
      ch_nut(ich)%k_l = ch_nut(ich)%k_l * 1.e-3 * 60.

!! change units from day to hour if hourly (subdaily) routing is performed
      !if (time%step > 0) then
        ch_nut(ich)%mumax = ch_nut(ich)%mumax / real(time%step)
        ch_nut(ich)%rhoq = ch_nut(ich)%rhoq / real(time%step)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\mu_{a,20}$, $\mu_a$ | `gra`, `Theta(gra,thgra,wtmp)` | Calculated |
| $\mu_{\max}$ | `ch_nut(jnut)%mumax` | [alg_grow](../../../../../introduction-1/channels/nutrients.cha/alg_grow.md) in `nutrients.cha`, divided by the number of time steps |
| $FL$ | `fll` | Calculated |
| $fr_{\text{DL}}$, $T_{\text{DL}}$ | `daylth / 24.`, `wgn_pms(iwgn)%daylth` | Dormancy day-length threshold |
| $\overline{I}_{\text{phosyn},\text{hr}}$ | `algi` | Calculated; 0.00001 if the threshold is zero or less |
| $fr_{\text{phosyn}}$ | `ch_nut(jnut)%tfact` | [slr_act](../../../../../introduction-1/channels/nutrients.cha/slr_act.md); 0.3 if not positive |
| $H_{\text{day}}$ | `wst(iwst)%weat%solrad` | Weather station (MJ/m²) |
| $K_L$ | `ch_nut(jnut)%k_l` | [lt_co](../../../../../introduction-1/channels/nutrients.cha/lt_co.md), converted on reading |
| $k_l$, $k_{l,0}$, $k_{l,1}$, $k_{l,2}$ | `lambda`, `lambda0`, `lambda1`, `lambda2` | [lt_nonalg](../../../../../introduction-1/channels/nutrients.cha/lt_nonalg.md), [alg_shd_l](../../../../../introduction-1/channels/nutrients.cha/alg_shd_l.md), [alg_shd_nl](../../../../../introduction-1/channels/nutrients.cha/alg_shd_nl.md) |
| $\alpha_0$, $\text{algae}$ | `ai0`, `algcon` | [chla_alg](../../../../../introduction-1/channels/nutrients.cha/chla_alg.md); incoming biomass |
| $\text{depth}$ | `rchdep` | Rating-curve depth (m) |
| $FN$, $K_N$ | `fnn`, `k_n` | [const_n](../../../../../introduction-1/channels/nutrients.cha/const_n.md) |
| $C_{\text{NO3}}$, $C_{\text{NH4}}$ | `cinn` | Stored channel masses |
| $FP$, $K_P$, $C_{\text{solP}}$ | `fpp`, `k_p`, `ht3%solp` | [const_p](../../../../../introduction-1/channels/nutrients.cha/const_p.md); incoming concentration |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |

The growth option is set by [q2e_alg](../../../../../introduction-1/channels/nutrients.cha/q2e_alg.md).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Daylength:** [`cli_initwgn.f90#L135-L148`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L135-L148) supplies the dormancy day-length threshold where the day's daylength is needed. With the default dormancy setting it is between -1 and 1 hour, so the light factor is far too small, and at latitudes of 20 degrees or less it can be negative (from source reading).
* **Self-shading has no effect:** The extinction coefficient is limited to the non-algal value in [`ch_watqual4.f90#L165-L171`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L165-L171), which removes the linear and nonlinear shading terms (from source reading).
* **Nitrogen limitation uses masses:** [`ch_watqual4.f90#L137`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L137) adds stored ammonium and nitrate masses in kilograms instead of concentrations (from source reading).

</details>

### Changes from SWAT 2009

- Only the daily form of the light factor is used. The hourly form (SWAT 2009 equations 7:3.1.8 and 7:3.1.9) is not part of SWAT+.

### Related literature

- Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopf, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling*, 2nd ed. EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.1.2.1, equations 7:3.1.3–7:3.1.16, pp. 469–473. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=497)
