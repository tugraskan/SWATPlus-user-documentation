# USGS Regression Equations

Empirical storm-runoff regressions estimate constituent loads in ungauged urban watersheds. The U.S. Geological Survey (USGS) fitted these regressions to a national urban water-quality database using storm rainfall depth, drainage area, and imperviousness (Driver and Tasker, 1988). SWAT adapts the three-variable equation to an urban hydrologic response unit (HRU) by substituting impervious drainage area into the area predictor:

$$
Y = \frac{\beta_0}{2.205}
    \left(\frac{R_{\text{day}}}{25.4}\right)^{\beta_1}
    \left(\frac{A_{\text{HRU}} f_{\text{imp}}}{2.59}\right)^{\beta_2}
    (100 f_{\text{imp}} + 1)^{\beta_3}\,\beta_4
    \qquad \text{6:3.3.1}
$$

where:

* $Y$ is the predicted constituent load (kg),
* $R_{\text{day}}$ is the daily precipitation depth (mm),
* $A_{\text{HRU}}$ is the HRU drainage area ($\text{km}^2$),
* $f_{\text{imp}}$ is the total impervious fraction of the HRU (0 to 1, dimensionless),
* $\beta_0$ is the back-transformed intercept scaling the U.S. customary predictors to pounds of load,
* $\beta_1$, $\beta_2$, and $\beta_3$ are regression exponents (dimensionless),
* $\beta_4$ is the back-transformation bias-correction factor (dimensionless), and
* $25.4$, $2.59$, and $2.205$ convert mm/in, $\text{km}^2/\text{mi}^2$, and lb/kg, respectively (the third predictor uses percent impervious cover plus one).

Regression coefficients vary by constituent and mean annual precipitation category: Category I for watersheds with less than 508 mm/year, Category II for 508 to less than 1,016 mm/year, and Category III for at least 1,016 mm/year (Neitsch et al., 2011, p. 385, states strict inequalities at 508 and 1,016 mm).

**Table 6:3-3.** Urban regression coefficients from Driver and Tasker (1988), as printed in Neitsch et al. (2011, p. 386).

| Loading | Precipitation Category | $\beta_0$ | $\beta_1$ | $\beta_2$ | $\beta_3$ | $\beta_4$ |
| --- | :---: | ---: | ---: | ---: | ---: | ---: |
| Suspended solids | I | 1778.0 | 0.867 | 0.728 | 0.157 | 2.367 |
| Suspended solids | II | 812.0 | 1.236 | 0.436 | 0.202 | 1.938 |
| Suspended solids | III | 97.7 | 1.002 | 1.009 | 0.837 | 2.818 |
| Total nitrogen | I | 20.20 | 0.825 | 1.070 | 0.479 | 1.258 |
| Total nitrogen | II | 4.04 | 0.936 | 0.937 | 0.692 | 1.373 |
| Total nitrogen | III | 1.66 | 0.703 | 0.465 | 0.521 | 1.845 |
| Total phosphorus | I | 1.725 | 0.884 | 0.826 | 0.467 | 2.130 |
| Total phosphorus | II | 0.697 | 1.008 | 0.628 | 0.469 | 1.790 |
| Total phosphorus | III | 1.618 | 0.954 | 0.789 | 0.289 | 2.247 |
| COD | I | 407.0 | 0.626 | 0.710 | 0.379 | 1.518 |
| COD | II | 151.0 | 0.823 | 0.726 | 0.564 | 1.451 |
| COD | III | 102.0 | 0.851 | 0.601 | 0.528 | 1.978 |

Following Northern Virginia Planning District Commission (1979), total nitrogen is partitioned as 70 percent organic nitrogen and 30 percent nitrate, and total phosphorus as 75 percent organic phosphorus and 25 percent soluble phosphorus (orthophosphate).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Urban load regression $Y$ | 6:3.3.1 | Modified in [`regres.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L77-L82); uses `2.589` $\text{km}^2/\text{mi}^2$ rather than `2.59`. |
| Precipitation-region selection | Direct | [`cli_initwgn.f90#L197`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L197) and [`#L303-L310`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L303-L310) assign `508.` to region 2 and `1016.` to region 3. |
| Daily rainfall and runoff gates | Code-only safeguard | [`hru_urban.f90#L93-L98`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L98) requires both `w%precip > .1` and `surfq(j) > .1` mm. |
| Sediment weighting and silt assignment | Modified | [`hru_urban.f90#L100-L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L110) converts kg to metric tons, blends by `fimp`, and assigns all urban solids to silt. |
| Nitrogen and phosphorus splits | Direct | [`hru_urban.f90#L112-L119`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L112-L119) divides kg by `hru(j)%km * 100.` (ha), applies 70/30 and 75/25 splits, and blends by `fimp`. |
| COD load delivery | Not implemented | `Regres(1)` is stored in local `cod` at [`hru_urban.f90#L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L95) and never used in load updates. |
| Subdaily USGS regression | Not implemented | [`hru_control.f90#L589-L596`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) routes multi-step runs to [`hru_urbanhr.f90#L78-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urbanhr.f90#L78-L99), which only runs build-up/wash-off. |

#### Regression evaluation and load blending

For daily urban HRUs (`time%step == 1`), [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L98) invokes `Regres` when both precipitation and surface runoff exceed `0.1` mm:

[`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L93-L98)

```fortran
        case ("usgs_reg")                         !! USGS regression equations
        if (w%precip > .1 .and. surfq(j) > .1) then
          cod = Regres(1)
          sus_sol = Regres(2)
          tn = Regres(3)
          tp = Regres(4)
```

[`hru_control.f90#L116-L118`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L116-L118) resolves the weather-generator index `iwgen`, and [`regres.f90#L47-L75`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L47-L75) selects the constituent array and precipitation category `wgn_pms(iwgen)%ireg` before evaluating:

[`regres.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/regres.f90#L77-L82)

```fortran
      regres = beta(1,ii) * (w%precip / 25.4) ** beta(2,ii) *           &
              (hru(j)%km * urbdb(ulu)%fimp / 2.589) **beta(3,ii)*       &
              (urbdb(ulu)%fimp * 100. + 1.) ** beta(4,ii) * beta(5,ii)


      regres = regres / 2.205      !! convert from lbs to kg
```

Note that `regres` uses impervious drainage area (`hru(j)%km * urbdb(ulu)%fimp`), and [`hru_urban.f90#L100-L119`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L119) then applies an additional `urbdb(ulu)%fimp` blending weight against the background pervious load. Because `sedyld(j)` is in metric tons while `sus_sol` is in kg, `.001 * sus_sol` matches the metric-ton units of `sedyld(j)`. All regression sediment is assigned to silt, and `cod` (labeled "carbonaceous oxygen demand" in `regres` and TR-406, vs. chemical oxygen demand in Driver and Tasker, 1988) is discarded.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Predicted constituent load $Y$ | `Regres(1..4)` (`cod`, `sus_sol`, `tn`, `tp`) | Converted from lb to kg in `regres`; blended into `sedyld`, `silyld`, `surqno3`, `sedorgn`, `sedorgp`, `surqsolp` (`cod` unused) |
| Daily precipitation depth $R_{\text{day}}$ | `w%precip` | Input ([pcp.cli](../../../introduction-1/climate/pcp.cli-and-precipitation-data-files.md), mm) |
| HRU drainage area $A_{\text{HRU}}$ | `hru(j)%km` | Input ([area](../../../introduction-1/connectivity/hru.con/area.md) divided by `100.`, $\text{km}^2$) |
| Impervious fraction $f_{\text{imp}}$ | `urbdb(ulu)%fimp` | Input ([frac_imp](../../../introduction-1/databases/urban.urb/frac_imp.md)) |
| Regression coefficients $\beta_0$–$\beta_4$ | `beta(1..5, ii)` | Built-in arrays in `regres`; category from [wst](../../../introduction-1/connectivity/hru.con/wst.md), [wgn](../../../introduction-1/climate/weather-sta.cli/wgn.md), [pcp_ave](../../../introduction-1/climate/weather-wgn.cli/pcp_ave.md) |
| Urban dispatch and time step | `urb_ro`, `urb_ro-1`, `time%step` | Input ([urb_ro](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [urb_ro-1](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [step](../../../introduction-1/simulation-settings/time.sim/step.md)) |

### Changes from SWAT 2009

* SWAT+ obtains the precipitation category from the HRU's assigned weather generator and HRU drainage area from object connectivity rather than subbasin fractions.
* Equation 6:3.3.1 retains the impervious-area adaptation from SWAT 2009, using 2.589 in place of 2.59 km²/mi².
* Legacy SWAT 2009 regression inputs from Table 6:3-4 (Neitsch et al., 2011, p. 386) are preserved below for reference:

| Variable Name | Definition | Input File |
| --- | --- | --- |
| IURBAN | Urban simulation code | .mgt |
| URBLU | Urban land type identification number from urban database | .mgt |
| FIMP | Fraction of HRU that is impervious (TR-406 prints $f_{\text{imp}} = \text{FIMP} \times 100$) | urban.dat |
| PRECIPITATION | $R_{\text{day}}$: Precipitation on a given day (mm) | .pcp |
| HRU_FR | Fraction of subbasin area in HRU | .hru |
| SUB_KM | Area of subbasin ($\text{km}^2$) | .sub |
| PCPMM(mon) | Average amount of precipitation falling in month (mm) | .wgn |

### Related literature

* Driver and Tasker (1988), USGS Open-File Report 88-191, Equation 3 and Table 3, gives the back-transformed, bias-corrected regression equations and coefficients ([USGS report](https://pubs.usgs.gov/of/1988/0191/report.pdf); [theory references](../../references.md)).
* Neitsch et al. (2011), Section 6:3.3, Eq. 6:3.3.1, and Tables 6:3-3 and 6:3-4, pp. 385–386, documents the SWAT adaptation. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, pp. 385–386](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=412).
* Northern Virginia Planning District Commission (1979) provides the nitrogen and phosphorus partition fractions (included in the [theory references](../../references.md)).
