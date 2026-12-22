# USGS Regression Equations

Empirical storm-runoff regressions estimate constituent loads in ungauged urban watersheds. The USGS fitted the regressions to urban storm data using rainfall depth, total contributing drainage area, and percent impervious cover. SWAT 2009 adapted the three-variable model to an urban hydrologic response unit (HRU) by using its impervious drainage area in the area term.

$$
Y = \frac{\beta_0}{2.205}
    \left(\frac{R_{\text{day}}}{25.4}\right)^{\beta_1}
    \left(\frac{A_{\text{HRU}} f_{\text{imp}}}{2.589}\right)^{\beta_2}
    (100 f_{\text{imp}} + 1)^{\beta_3}\beta_4
    \qquad \text{6:3.3.1}
$$

where:

- $Y$ is the predicted constituent load (kg).
- $\beta_0$ is the back-transformed intercept, which scales the U.S. customary predictors to pounds of load.
- $R_{\text{day}}$ is the daily precipitation depth (mm).
- $\beta_1$, $\beta_2$, and $\beta_3$ are dimensionless exponents.
- $A_{\text{HRU}}$ is the HRU drainage area (km²).
- $f_{\text{imp}}$ is the dimensionless impervious fraction of the HRU (0 to 1).
- $\beta_4$ is the dimensionless back-transformation bias correction.

The factors 25.4, 2.589, and 2.205 are in mm/in, km²/mi², and lb/kg, respectively. The third predictor uses the numerical impervious percentage plus one.

Coefficient sets vary by constituent and mean annual precipitation region. The three USGS regions cover less than 508 mm/year, 508 to less than 1,016 mm/year, and at least 1,016 mm/year.

![Table 6:3-3. Urban regression coefficients by constituent and precipitation region.](../../../.gitbook/assets/ua2.jpg)

The SWAT 2009 partition assigns 70% of total nitrogen to organic nitrogen and 30% to nitrate. It assigns 75% of total phosphorus to organic phosphorus and 25% to orthophosphate. The resulting urban load is combined with the load from pervious surfaces as described in [Urban Areas](README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:3.3.1 Storm load regression | $Y = \frac{\beta_0}{2.205} \left(\frac{R_{\text{day}}}{25.4}\right)^{\beta_1} \left(\frac{A_{\text{HRU}} f_{\text{imp}}}{2.589}\right)^{\beta_2} (100 f_{\text{imp}} + 1)^{\beta_3}\beta_4$ | **Modified**. [regres.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L77-L82) retains the power-law form and uses 2.589 km²/mi² in place of 2.59. |
| Precipitation-region selection | Not an equation | **Direct**. [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L303-L310) assigns exactly 508 mm/year to region II and exactly 1,016 mm/year to region III. |
| Daily rainfall and runoff thresholds | Not an equation | **Code-only safeguard**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L98) requires both depths to be strictly greater than 0.1 mm. |
| Regression sediment and silt | Not an equation | **Modified**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L110) blends the converted regression mass with existing loads and treats all regression solids as silt. |
| Fixed nitrogen and phosphorus splits | Not an equation | **Direct**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L112-L119) applies the 70/30 and 75/25 splits. |
| Nitrate from solids concentration | Not an equation | **Not implemented**. The regression branch uses 30% of predicted total nitrogen. The real-valued `tno3conc` database field applies to [build-up/wash-off](build-up-wash-off/README.md). Only the subdaily wash-off nitrate load is assigned to an integer. |
| COD delivery | Not an equation | **Not implemented**. [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L119) evaluates `Regres(1)` into local `cod` and carries only sediment and nutrient terms into the load updates. |
| Subdaily regression | Not an equation | **Not implemented**. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) dispatches by time step. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L99) enters build-up/wash-off without testing the daily loading method. |

For HRUs with a resolved urban land type, [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) calls the daily urban routine for one step per day and the subdaily build-up/wash-off routine for multiple steps. In the daily `usgs_reg` branch, both precipitation and surface runoff must exceed 0.1 mm, as shown in [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L98):

```fortran
        case ("usgs_reg")                         !! USGS regression equations
        if (w%precip > .1 .and. surfq(j) > .1) then
          cod = Regres(1)
          sus_sol = Regres(2)
          tn = Regres(3)
          tp = Regres(4)
```

[cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L197-L197) sums the weather generator's monthly precipitation totals, and [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L303-L310) assigns the three regions at the thresholds above. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L116-L118) obtains the generator index from the HRU weather station. [regres.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L67-L75) selects the region and the constituent coefficients from the arrays in [regres.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L47-L63). [regres.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L77-L82) evaluates the regression:

```fortran
      regres = beta(1,ii) * (w%precip / 25.4) ** beta(2,ii) *           &
              (hru(j)%km * urbdb(ulu)%fimp / 2.589) **beta(3,ii)*       &
              (urbdb(ulu)%fimp * 100. + 1.) ** beta(4,ii) * beta(5,ii)


      regres = regres / 2.205      !! convert from lbs to kg
```

The daily routine converts predicted suspended solids from kg to metric tons, weights the urban term by `fimp`, and retains the prior sediment and particle loads at weight `1 - fimp`. It assigns all of the regression sediment contribution to silt. The area term inside the regression already uses impervious area, and the additional `fimp` multiplier is a separate load-blending step. For nitrogen and phosphorus, the routine first divides the predicted kg by HRU area in hectares, then blends the urban and prior loads using the same weights. See [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L119).

Inputs and state used on this page:

- Urban dispatch & time step: `urb_ro`, `urb_ro-1`, `time%step`. [`urb_ro`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [`urb_ro-1`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [`step`](../../../introduction-1/simulation-settings/time.sim/step.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Predicted constituent load $Y$ | `Regres(1..4)` (`cod`, `sus_sol`, `tn`, `tp`) | Converted from lb to kg in `regres`; blended into `sedyld`, `silyld`, `surqno3`, `sedorgn`, `sedorgp`, `surqsolp` in `hru_urban` (`cod` unused) |
| Daily precipitation depth $R_{\text{day}}$ | `w%precip` | Assigned weather station precipitation via [pcp.cli](../../../introduction-1/climate/pcp.cli-and-precipitation-data-files.md) (`> 0.1` mm threshold; mm) |
| HRU drainage area $A_{\text{HRU}}$ | `hru(j)%km` | [HRU area](../../../introduction-1/connectivity/hru.con/area.md) divided by `100.` in `hrudb_init` ($\text{km}^2$) |
| Impervious fraction $f_{\text{imp}}$ | `urbdb(ulu)%fimp` | [Impervious fraction](../../../introduction-1/databases/urban.urb/frac_imp.md) in `urban.urb` (`2.589` $\text{km}^2/\text{mi}^2$ divisor in `regres`) |
| Regression coefficients $\beta_0$, $\beta_1$, $\beta_2$, $\beta_3$, $\beta_4$ | `beta(1..5, ii)` | Built-in regional regression arrays in `regres` chosen via [wst](../../../introduction-1/connectivity/hru.con/wst.md), [wgn](../../../introduction-1/climate/weather-sta.cli/wgn.md), [pcp_ave](../../../introduction-1/climate/weather-wgn.cli/pcp_ave.md) |

### Changes from SWAT 2009

SWAT+ selects the coefficient region through the HRU's weather generator and uses the HRU area from the connectivity data. The regression retains the impervious-area adaptation described in the SWAT 2009 manual. The daily SWAT+ branch computes a local COD value, where the manual describes no COD calculation. The original USGS coefficients represent chemical oxygen demand. The regression result is unused in the daily load update. The conversion between square kilometers and square miles is 2.589 in SWAT+ and 2.59 in the SWAT 2009 equation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:3.3, Eq. 6:3.3.1 and Table 6:3-3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Driver, N.E. and G.D. Tasker. 1988. Techniques for estimation of storm-runoff loads, volumes, and selected constituent concentrations in urban watersheds in the United States. U.S. Dept. of the Interior, U.S. Geological Survey: Books and Open-File Reports Section 88-191.
- Northern Virginia Planning District Commission. 1979. Guidebook for screening urban nonpoint pollution management strategies: a final report prepared for Metropolitan Washington Council of Governments. Northern Virginia Planning District Commission, Falls Church, VA.
