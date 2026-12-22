# Local Specific Growth Rate of Algae

The local specific growth rate of algae is a function of the availability of required nutrients, light and temperature. SWAT+ first calculates the growth rate at $20\,^\circ\text{C}$ and then adjusts the growth rate for water temperature. The user has three options for calculating the impact of nutrients and light on growth: multiplicative, limiting nutrient, and harmonic mean.

The multiplicative option multiplies the growth factors for light, nitrogen and phosphorus together to determine their net effect on the local algal growth rate. This option has its biological basis in the multiplicative effects of enzymatic processes involved in photosynthesis:

$$
\mu_{a,20} = \mu_{\max} \cdot FL \cdot FN \cdot FP \qquad \text{7:3.1.3}
$$

where:

- $\mu_{a,20}$ is the local specific algal growth rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\mu_{\max}$ is the maximum specific algal growth rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $FL$ is the algal growth attenuation factor for light.
- $FN$ is the algal growth limitation factor for nitrogen.
- $FP$ is the algal growth limitation factor for phosphorus.

The limiting nutrient option calculates the local algal growth rate as limited by light and the most limiting nutrient. This approach is based on Liebig's law of the minimum, which states that growth is limited by the resource in shortest supply:

$$
\mu_{a,20} = \mu_{\max} \cdot FL \cdot \min(FN, FP) \qquad \text{7:3.1.4}
$$

where:

- $\mu_{a,20}$ is the local specific algal growth rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\mu_{\max}$ is the maximum specific algal growth rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $FL$ is the algal growth attenuation factor for light.
- $FN$ is the algal growth limitation factor for nitrogen.
- $FP$ is the algal growth limitation factor for phosphorus.

The harmonic mean is mathematically analogous to the total resistance of two resistors in parallel and can be considered a compromise between Equations 7:3.1.3 and 7:3.1.4. The algal growth rate is controlled by a multiplicative relation between light and nutrients, while the nutrient/nutrient interactions are represented by a harmonic mean:

$$
\mu_{a,20} = \mu_{\max} \cdot FL \cdot \frac{2}{\left(\frac{1}{FN} + \frac{1}{FP}\right)} \qquad \text{7:3.1.5}
$$

where:

- $\mu_{a,20}$ is the local specific algal growth rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\mu_{\max}$ is the maximum specific algal growth rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $FL$ is the algal growth attenuation factor for light.
- $FN$ is the algal growth limitation factor for nitrogen.
- $FP$ is the algal growth limitation factor for phosphorus.

Calculation of the growth limiting factors for light, nitrogen and phosphorus are reviewed in the following sections.

### Algal Growth Limiting Factor for Light

A number of mathematical relationships between photosynthesis and light have been developed. All relationships show an increase in photosynthetic rate with increasing light intensity up to a maximum or saturation value. The algal growth limiting factor for light is calculated using a Monod half-saturation method:

$$
FL_z = \frac{I_{\text{phosyn},z}}{K_L + I_{\text{phosyn},z}} \qquad \text{7:3.1.6}
$$

where:

- $FL_z$ is the algal growth attenuation factor for light at depth $z$.
- $I_{\text{phosyn},z}$ is the photosynthetically-active light intensity at a depth $z$ below the water surface ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).
- $K_L$ is the half-saturation coefficient for light ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).

Photosynthetically-active light is radiation with a wavelength between 400 and 700 nm. The half-saturation coefficient for light is defined as the light intensity at which the algal growth rate is 50% of the maximum growth rate and is defined by the user.

Photosynthesis is assumed to occur throughout the depth of the water column. The variation in light intensity with depth is defined by Beer's law:

$$
I_{\text{phosyn},z} = I_{\text{phosyn},\text{hr}} \exp(-k_l \cdot z) \qquad \text{7:3.1.7}
$$

where:

- $I_{\text{phosyn},z}$ is the photosynthetically-active light intensity at a depth $z$ below the water surface ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).
- $I_{\text{phosyn},\text{hr}}$ is the photosynthetically-active solar radiation reaching the water surface ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).
- $k_l$ is the light extinction coefficient ($\text{m}^{-1}$).
- $z$ is the depth from the water surface ($\text{m}$).

Integrating the two relationships over the depth of flow gives a depth-averaged light factor. For a daily calculation, that factor is averaged over the daylight hours and scaled by their share of the day:

$$
FL = 0.92 \cdot fr_{\text{DL}} \cdot \left(\frac{1}{k_l \cdot \text{depth}}\right) \cdot \ln\left[\frac{K_L + \overline{I}_{\text{phosyn},\text{hr}}}{K_L + \overline{I}_{\text{phosyn},\text{hr}} \exp(-k_l \cdot \text{depth})}\right] \qquad \text{7:3.1.8}
$$

where:

- $FL$ is the algal growth attenuation factor for light.
- $fr_{\text{DL}}$ is the fraction of daylight hours.
- $k_l$ is the light extinction coefficient ($\text{m}^{-1}$).
- $K_L$ is the half-saturation coefficient for light ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).
- $\overline{I}_{\text{phosyn},\text{hr}}$ is the daylight average photosynthetically-active light intensity ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).

The fraction of daylight hours is calculated:

$$
fr_{\text{DL}} = \frac{T_{\text{DL}}}{24} \qquad \text{7:3.1.9}
$$

where:

- $fr_{\text{DL}}$ is the fraction of daylight hours.
- $T_{\text{DL}}$ is the daylength ($\text{hr}$).

$\overline{I}_{\text{phosyn},\text{hr}}$ is calculated:

$$
\overline{I}_{\text{phosyn},\text{hr}} = \frac{fr_{\text{phosyn}} \cdot H_{\text{day}}}{T_{\text{DL}}} \qquad \text{7:3.1.10}
$$

where:

- $\overline{I}_{\text{phosyn},\text{hr}}$ is the daylight average photosynthetically-active light intensity ($\text{MJ}/(\text{m}^2\cdot\text{hr})$).
- $fr_{\text{phosyn}}$ is the fraction of solar radiation that is photosynthetically active.
- $H_{\text{day}}$ is the solar radiation reaching the water surface in a given day ($\text{MJ/m}^2$).
- $T_{\text{DL}}$ is the daylength ($\text{hr}$).

Chapter 1:1 describes the calculation of daily radiation and daylength.

The light extinction coefficient $k_l$ is calculated as a function of the algal density using the nonlinear equation:

$$
k_l = k_{l,0} + k_{l,1} \cdot \alpha_0 \cdot \text{algae} + k_{l,2} \cdot (\alpha_0 \cdot \text{algae})^{2/3} \qquad \text{7:3.1.11}
$$

where:

- $k_l$ is the light extinction coefficient ($\text{m}^{-1}$).
- $k_{l,0}$ is the non-algal portion of the light extinction coefficient ($\text{m}^{-1}$).
- $k_{l,1}$ is the linear algal self shading coefficient ($\text{m}^{-1}(\mu\text{g chla/L})^{-1}$).
- $\alpha_0$ is the ratio of chlorophyll $a$ to algal biomass ($\mu\text{g chla/mg alg}$).
- $\text{algae}$ is the algal biomass concentration ($\text{mg alg/L}$).
- $k_{l,2}$ is the nonlinear algal self shading coefficient ($\text{m}^{-1}(\mu\text{g chla/L})^{-2/3}$).

When $k_{l,1} = k_{l,2} = 0$, no algal self-shading is simulated; when $k_{l,1} \neq 0$ and $k_{l,2} = 0$, linear self-shading is modeled; and when both are nonzero, non-linear self-shading is modeled. The Riley equation (Bowie et al., 1985) defines $k_{l,1} = 0.0088\,\text{m}^{-1}(\mu\text{g chla/L})^{-1}$ and $k_{l,2} = 0.054\,\text{m}^{-1}(\mu\text{g chla/L})^{-2/3}$.

### Algal Growth Limiting Factor for Nutrients

The algal growth limiting factor for nitrogen is defined by a Monod expression, assuming algae use both ammonium and nitrate as inorganic nitrogen:

$$
FN = \frac{(C_{\text{NO3}} + C_{\text{NH4}})}{(C_{\text{NO3}} + C_{\text{NH4}}) + K_N} \qquad \text{7:3.1.12}
$$

where:

- $FN$ is the algal growth limitation factor for nitrogen.
- $C_{\text{NO3}}$ is the concentration of nitrate in the reach ($\text{mg N/L}$).
- $C_{\text{NH4}}$ is the concentration of ammonium in the reach ($\text{mg N/L}$).
- $K_N$ is the Michaelis-Menten half-saturation constant for nitrogen ($\text{mg N/L}$).

The algal growth limiting factor for phosphorus is also defined by a Monod expression:

$$
FP = \frac{C_{\text{solP}}}{C_{\text{solP}} + K_P} \qquad \text{7:3.1.13}
$$

where:

- $FP$ is the algal growth limitation factor for phosphorus.
- $C_{\text{solP}}$ is the concentration of phosphorus in solution in the reach ($\text{mg P/L}$).
- $K_P$ is the Michaelis-Menten half-saturation constant for phosphorus ($\text{mg P/L}$).

Typical values for $K_N$ range from $0.01$ to $0.30\,\text{mg N/L}$ while $K_P$ ranges from $0.001$ to $0.05\,\text{mg P/L}$.

Once the algal growth rate at $20\,^\circ\text{C}$ is calculated, the rate coefficient is adjusted for water temperature:

$$
\mu_a = \mu_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.14}
$$

where:

- $\mu_a$ is the local specific growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\mu_{a,20}$ is the local specific algal growth rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.1.3 Multiplicative option | $\mu_{a,20} = \mu_{\max} \cdot FL \cdot FN \cdot FP$ | **Direct**. Selected with option 1. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L194-L196) |
| 7:3.1.4 Limiting nutrient option | $\mu_{a,20} = \mu_{\max} \cdot FL \cdot \min(FN, FP)$ | **Direct**. Selected with option 2, the default. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L197-L199) |
| 7:3.1.5 Harmonic mean option | $\mu_{a,20} = \mu_{\max} \cdot FL \cdot \frac{2}{\left(\frac{1}{FN} + \frac{1}{FP}\right)}$ | **Direct**. Selected with option 3. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L200-L206) |
| 7:3.1.6 Light factor at depth | $FL_z = \frac{I_{\text{phosyn},z}}{K_L + I_{\text{phosyn},z}}$ | **Direct**. Enters through its depth integral. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L186-L187) |
| 7:3.1.7 Light attenuation with depth | $I_{\text{phosyn},z} = I_{\text{phosyn},\text{hr}} \exp(-k_l \cdot z)$ | **Direct**. Enters through its depth integral. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L186-L187) |
| 7:3.1.8 Daily light factor | $FL = 0.92 \cdot fr_{\text{DL}} \cdot \left(\frac{1}{k_l \cdot \text{depth}}\right) \cdot \ln\left[\frac{K_L + \overline{I}_{\text{phosyn},\text{hr}}}{K_L + \overline{I}_{\text{phosyn},\text{hr}} \exp(-k_l \cdot \text{depth})}\right]$ | **Direct**. Always used, including in subdaily runs. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L186-L188) |
| 7:3.1.9 Fraction of daylight hours | $fr_{\text{DL}} = \frac{T_{\text{DL}}}{24}$ | **Direct**. Uses the daylength of the weather generator station. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L188) |
| 7:3.1.10 Average light intensity | $\overline{I}_{\text{phosyn},\text{hr}} = \frac{fr_{\text{phosyn}} \cdot H_{\text{day}}}{T_{\text{DL}}}$ | **Direct**. Uses the daily solar radiation of the weather record. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L175-L182) |
| 7:3.1.11 Light extinction | $k_l = k_{l,0} + k_{l,1} \cdot \alpha_0 \cdot \text{algae} + k_{l,2} \cdot (\alpha_0 \cdot \text{algae})^{2/3}$ | **Modified**. The result cannot exceed the non-algal coefficient, so self-shading has no effect (suspected bug). [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L162-L169) |
| 7:3.1.12 Nitrogen factor | $FN = \frac{(C_{\text{NO3}} + C_{\text{NH4}})}{(C_{\text{NO3}} + C_{\text{NH4}}) + K_N}$ | **Modified**. Uses stored mass where the equation requires concentration (suspected bug). [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L137) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L172) |
| 7:3.1.13 Phosphorus factor | $FP = \frac{C_{\text{solP}}}{C_{\text{solP}} + K_P}$ | **Direct**. Uses the incoming concentration. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L173) |
| 7:3.1.14 Temperature adjustment | $\mu_a = \mu_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)}$ | **Direct**. Applied where the rate is used. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L327) |
| Hourly light factor | Not an equation | **Not implemented**. Subdaily runs use the daily light factor. |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates light extinction `lambda` (Equation 7:3.1.11), nutrient Monod factors `fnn` and `fpp` (Equations 7:3.1.12–7:3.1.13), daily light intensity `algi` and light attenuation `fll` (Equations 7:3.1.8–7:3.1.10, and a value of 0.00001 on days without daylight), and `gra` via `select case (ch_nut(jnut)%igropt)` (Equations 7:3.1.3–7:3.1.5) whenever `algcon < 5000.`:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L162-L208)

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

The `lambda > ch_nut(jnut)%lambda0` cap immediately clamps away the positive linear and nonlinear self-shading terms (`lambda1`, `lambda2`). In addition, [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90) converts `k_l` from input units `kJ/(m^2*min)` to `MJ/(m^2*hr)` (`* 1.e-3 * 60.`) and divides `mumax` and `rhoq` unconditionally by `real(time%step)`:

[ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L82-L88)

```fortran
!! convert units on k_l:read in as kJ/(m2*min), use as MJ/(m2*hr)
      ch_nut(ich)%k_l = ch_nut(ich)%k_l * 1.e-3 * 60.

!! change units from day to hour if hourly (subdaily) routing is performed
      !if (time%step > 0) then
        ch_nut(ich)%mumax = ch_nut(ich)%mumax / real(time%step)
        ch_nut(ich)%rhoq = ch_nut(ich)%rhoq / real(time%step)
```

The available nitrogen is read from the reach storage record (`cinn = ch_stor(jrch)%nh3 + ch_stor(jrch)%no3`, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L137)). These values are masses in kilograms, although the Monod constant is in milligrams per liter. This is a suspected bug.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Maximum growth rate $\mu_{\max}$ (1/day) | `ch_nut(jnut)%mumax` | [alg\_grow](../../../../../introduction-1/channels/nutrients.cha/alg_grow.md); 2.0 when the entry is zero or negative. Divided by the number of time steps per day |
| Light constant $K_L$ ($\text{MJ}/(\text{m}^2\cdot\text{h})$) | `ch_nut(jnut)%k_l` | [lt\_co](../../../../../introduction-1/channels/nutrients.cha/lt_co.md); 0.75 when the entry is zero or negative. Entered in $\text{kJ}/(\text{m}^2\cdot\text{min})$ and converted when read |
| Active fraction $fr_{\text{phosyn}}$ | `ch_nut(jnut)%tfact` | [slr\_act](../../../../../introduction-1/channels/nutrients.cha/slr_act.md); 0.3 when the entry is zero or negative |
| Extinction coefficient $k_{l,0}$ (1/m) | `ch_nut(jnut)%lambda0` | [lt\_nonalg](../../../../../introduction-1/channels/nutrients.cha/lt_nonalg.md); 1.0 when the entry is zero or negative. Also acts as the upper limit of the total |
| Self-shading coefficient $k_{l,1}$ | `ch_nut(jnut)%lambda1` | [alg\_shd\_l](../../../../../introduction-1/channels/nutrients.cha/alg_shd_l.md); 0.03 when the entry is zero or negative |
| Self-shading coefficient $k_{l,2}$ | `ch_nut(jnut)%lambda2` | [alg\_shd\_nl](../../../../../introduction-1/channels/nutrients.cha/alg_shd_nl.md); 0.054 when the entry is zero or negative |
| Chlorophyll ratio $\alpha_0$ | `ch_nut(jnut)%ai0` | [chla\_alg](../../../../../introduction-1/channels/nutrients.cha/chla_alg.md); 50 when the entry is zero or negative |
| Nitrogen constant $K_N$ (mg/L) | `ch_nut(jnut)%k_n` | [const\_n](../../../../../introduction-1/channels/nutrients.cha/const_n.md); 0.02 when the entry is zero or negative |
| Phosphorus constant $K_P$ (mg/L) | `ch_nut(jnut)%k_p` | [const\_p](../../../../../introduction-1/channels/nutrients.cha/const_p.md); 0.025 when the entry is zero or negative |
| Rates $\mu_{a,20}$, $\mu_a$ (1/day) | `gra`, `Theta(gra, thgra, wtmp)` | Calculated; the growth option `igropt` is [q2e\_alg](../../../../../introduction-1/channels/nutrients.cha/q2e_alg.md) |
| Factors $FL$, $FL_z$, $FN$, $FP$ | `fll`, `fnn`, `fpp` | Calculated; $FL_z$ enters through its depth integral |
| Light extinction $k_l$ (1/m) | `lambda` | Calculated |
| Light intensity $\overline{I}_{\text{phosyn},\text{hr}}$, $I_{\text{phosyn},\text{hr}}$, $I_{\text{phosyn},z}$ | `algi` | Daylight average; the value at depth enters through the integral |
| Radiation $H_{\text{day}}$, daylength $T_{\text{DL}}$, fraction $fr_{\text{DL}}$ | `wst(iwst)%weat%solrad`, `wgn_pms(iwgn)%daylth` | Weather record and weather generator station of the channel |
| Concentrations $C_{\text{NO3}}$, $C_{\text{NH4}}$ | `cinn` | Stored masses in kilograms |
| Concentration $C_{\text{solP}}$ (mg/L) | `ht3%solp` | Incoming concentration |
| Algal biomass $\text{algae}$ (mg/L) | `algcon` | Converted from chlorophyll |
| Depth $\text{depth}$ (m) | `rchdep` | Rating curve at the mean daily inflow rate |
| Depth $z$ (m) | No separate variable | Enters through the depth integral |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT+ keeps the three growth options, the nutrient factors, and the daily light factor. It does not calculate the separate hourly light factor of SWAT 2009 (equations 7:3.1.8 and 7:3.1.9). It also limits the light extinction coefficient to its non-algal part. The growth rate affects only the uptake of soluble phosphorus, because algal biomass does not change within a reach.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.1.2.1, Eq. 7:3.1.3–7:3.1.16 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Bowie, G.L. W.B. Mills, D.B. Porcella, C.L. Campbell, J.R. Pagenkopt, G.L. Rupp, K.M. Johnson, P.W.H. Chan, and S.A. Gherini. 1985. Rates, constants, and kinetic formulations in surface water quality modeling, 2nd ed. EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
