# USGS Regression Equations

Empirical storm-runoff regressions estimate constituent loads in ungauged urban watersheds. The USGS fitted the regressions to urban storm data using rainfall depth, total contributing drainage area, and percent impervious cover. SWAT 2009 adapted the three-variable model to an urban hydrologic response unit (HRU) by using its impervious drainage area in the area term.

$$
Y = \frac{\beta_0}{2.205}
    \left(\frac{R_{\text{day}}}{25.4}\right)^{\beta_1}
    \left(\frac{A_{\text{HRU}} f_{\text{imp}}}{2.59}\right)^{\beta_2}
    (100 f_{\text{imp}} + 1)^{\beta_3}\beta_4
    \qquad \text{6:3.3.1}
$$

where:

- $Y$ is the predicted constituent load (kg).
- $R_{\text{day}}$ is the daily precipitation depth (mm).
- $A_{\text{HRU}}$ is the HRU drainage area (km²).
- $f_{\text{imp}}$ is the dimensionless impervious fraction of the HRU (0 to 1).
- $\beta_0$ is the back-transformed intercept, which scales the U.S. customary predictors to pounds of load. $\beta_1$, $\beta_2$, and $\beta_3$ are dimensionless exponents. $\beta_4$ is the dimensionless back-transformation bias correction.
- The factors 25.4, 2.59, and 2.205 are in mm/in, km²/mi², and lb/kg, respectively. The third predictor uses the numerical impervious percentage plus one.

Coefficient sets vary by constituent and mean annual precipitation region. The three USGS regions cover less than 508 mm/year, 508 to less than 1,016 mm/year, and at least 1,016 mm/year.

![Table 6:3-3. Urban regression coefficients by constituent and precipitation region.](../../../.gitbook/assets/ua2.jpg)

The SWAT 2009 partition assigns 70% of total nitrogen to organic nitrogen and 30% to nitrate. It assigns 75% of total phosphorus to organic phosphorus and 25% to orthophosphate.

### Source Code Implementation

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

| Input | How SWAT+ uses it |
| --- | --- |
| [Urban land type](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) and [urban loading method](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md) | Resolve the urban record and select `usgs_reg` in the daily routine. |
| [Impervious fraction](../../../introduction-1/databases/urban.urb/frac_imp.md) | Supplies `fimp` for both impervious predictors and for the urban and pervious weights. |
| [HRU area](../../../introduction-1/connectivity/hru.con/area.md) | Initializes `hru(j)%km` by dividing hectares by 100 in [hrudb_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L25-L26). The daily nutrient update uses `hru(j)%km * 100.`. |
| [Precipitation series](../../../introduction-1/climate/pcp.cli-and-precipitation-data-files.md) | Daily precipitation supplied to `w%precip` enters the regression and its threshold. |
| [Weather station](../../../introduction-1/connectivity/hru.con/wst.md), [weather generator station](../../../introduction-1/climate/weather-sta.cli/wgn.md), and [monthly precipitation](../../../introduction-1/climate/weather-wgn.cli/pcp_ave.md) | Identify the monthly precipitation totals used to choose the regression region. |
| [Time steps per day](../../../introduction-1/simulation-settings/time.sim/step.md) | One step per day reaches the daily method selector. Multiple steps reach the subdaily build-up/wash-off routine. |

| Equation or behavior | Status | SWAT+ at 43ce5456 |
| --- | --- | --- |
| 6:3.3.1, load regression | Modified | [regres.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L77-L82) retains the power-law form and uses 2.589 km²/mi² in place of 2.59. |
| Precipitation-region selection | Direct | [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L303-L310) assigns exactly 508 mm/year to region II and exactly 1,016 mm/year to region III. |
| Daily rainfall and runoff thresholds | Code-only safeguard | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L98) requires both depths to be strictly greater than 0.1 mm. |
| Regression sediment and silt | Modified | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L110) blends the converted regression mass with existing loads and treats all regression solids as silt. |
| Fixed nitrogen and phosphorus splits | Direct | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L112-L119) applies the 70/30 and 75/25 splits. |
| Nitrate from solids concentration | Not implemented | The regression branch uses 30% of predicted total nitrogen. The real-valued `tno3conc` database field applies to [build-up/wash-off](build-up-wash-off/README.md). Only the subdaily wash-off nitrate load is assigned to an integer. |
| COD delivery | Not implemented | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L119) evaluates `Regres(1)` into local `cod` and carries only sediment and nutrient terms into the load updates. |
| Subdaily regression | Not implemented | [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) dispatches by time step. [hru_urbanhr.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L99) enters build-up/wash-off without testing the daily loading method. |

### Changes from SWAT 2009

SWAT+ selects the coefficient region through the HRU's weather generator and uses the HRU area from the connectivity data. Equation 6:3.3.1 retains the impervious-area adaptation described in the SWAT 2009 manual. The daily SWAT+ branch computes a local COD value, where the manual describes no COD calculation. The original USGS coefficients represent chemical oxygen demand. The regression result is unused in the daily load update.

### Related literature

- **Tier A (Primary checked)** Driver and Tasker (1988), USGS Open-File Report 88-191. Equation 3 and Table 3 give the back-transformed, bias-corrected form and selected storm-load coefficients. The report's predictor is total contributing drainage area in square miles. SWAT substituted impervious HRU area for that predictor. [USGS report](https://pubs.usgs.gov/of/1988/0191/report.pdf)
- **Tier B (Secondary checked)** Neitsch et al. (2011), SWAT 2009 Theoretical Documentation, pp. 385-386. Equation 6:3.3.1 and Table 6:3-3 document the SWAT adaptation. [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=412)
- **Tier C (Inherited)** Northern Virginia Planning District Commission (1979), cited by SWAT 2009 for the nitrogen and phosphorus splits. [Theory references](../../references.md)
- **Tier E (Code-only safeguard)** The paired 0.1 mm thresholds come from the pinned daily branch.
