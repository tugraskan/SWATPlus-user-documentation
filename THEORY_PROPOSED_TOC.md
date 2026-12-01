# Proposed SWAT+ Theoretical Documentation TOC

Source: SWAT+ `dev` at `43ce5456613df2a4e6910464865557d657c34ff5`. Generated from `THEORY_RECONCILIATION_MATRIX.csv`; nothing under `io-docs/` was edited.

## Design rules

- Keep the existing 8 top-level sections (`Section 1`–`Section 8`) so legacy `n:x.y.z` equation numbers stay searchable. Do **not** add separate theory sections for Spatial Structure, Decision Tables, Water Allocation mechanics, or Calibration—those are already documented in `io-docs/introduction/basin/spatial-objects.md`, `io-docs/introduction/calibration.md`, and `io-docs/introduction-1/`, and theory pages link to them directly.
- Fold genuine new SWAT+ physics/chemistry into the existing 8 sections: Unit Hydrograph and Landscape Run-on into Chapter 2:1; 2-D `gwflow` into Chapter 2:4; Salinity and Other Constituents (Se, B, user constituents) as chapters under Section 3; and a single Water Allocation Balance/Loss page under Section 6 Water Management.
- `section-1-climate/untitled/` becomes `section-1-climate/chapter-1-1-energy/`. Add GitBook redirects for every moved or removed page.
- Retired pages are omitted; each gets a short "Earlier SWAT method (not implemented)" note on its active parent only where users are likely to search for the equation.
- New equations get section-local numbers with an `S` prefix (for example `7:S2.1`) so they cannot be mistaken for SWAT 2009 numbers. Retired numbers are never reused.
- Strip legacy GitBook emojis and double spaces from `SUMMARY.md` labels in touched sections.

## Proposed `io-docs/SUMMARY.md` tree

```markdown
## Theoretical Documentation

* [Section 1: Climate](theoretical-documentation/section-1-climate/README.md)
  * [Chapter 1:1 Energy](theoretical-documentation/section-1-climate/chapter-1-1-energy/README.md)
    * [1:1.1 Sun-Earth Relationships](theoretical-documentation/section-1-climate/chapter-1-1-energy/sun-earth-relationships/README.md)
      * [1:1.1.1 Distance between Earth and Sun](theoretical-documentation/section-1-climate/chapter-1-1-energy/sun-earth-relationships/distance-between-earth-and-sun.md)
      * [1:1.1.2 Solar Declination](theoretical-documentation/section-1-climate/chapter-1-1-energy/sun-earth-relationships/solar-declination.md)
      * [1:1.1.3 Solar Noon, Sunrise, Sunset, and Daylength](theoretical-documentation/section-1-climate/chapter-1-1-energy/sun-earth-relationships/solar-noon-sunrise-sunset-and-daylength.md)
    * [1:1.2 Solar Radiation](theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/README.md)
      * [1:1.2.1 Extraterrestrial Radiation](theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.1-extraterrestrial-radiation.md)
      * [1:1.2.2 Solar Radiation under Cloudless Skies](theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.2-solar-radiation-under-cloudless-skies.md)
      * [1:1.2.3 Daily Solar Radiation](theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.3-daily-solar-radiation.md)
      * [1:1.2.4 Hourly Solar Radiation](theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.4-hourly-solar-radiation.md)
      * [1:1.2.5 Daily Net Radiation](theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.5-daily-net-radiation.md)
    * [1:1.3 Temperature](theoretical-documentation/section-1-climate/chapter-1-1-energy/1-1.3-temperature/README.md)
      * [1:1.3.1 Daily Air Temperature](theoretical-documentation/section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.1-daily-air-temperature.md)
      * [1:1.3.3 Soil Temperature](theoretical-documentation/section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.3-soil-temperature.md)
      * [1:1.3.4 Water Temperature](theoretical-documentation/section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md)
  * [Chapter 1:2 Atmospheric Water](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/README.md)
    * [1:2.1 Precipitation](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.1-precipitation.md)
    * [1:2.2 Maximum Half-Hour Rainfall](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md)
    * [1:2.3 Water Vapor](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.3-water-vapor.md)
    * [1:2.4 Snow Cover](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.4-snow-cover.md)
    * [1:2.5 Snow Melt](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.5-snow-melt/README.md)
      * [1:2.5.1 Snow Pack Temperature](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.5-snow-melt/1-2.5.1-snow-pack-temperature/README.md)
        * [1:2.5.1.1 Snow Melt Equation](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.5-snow-melt/1-2.5.1-snow-pack-temperature/1-2.5.1.1-snow-melt-equation.md)
    * [1:2.6 Sub-daily and Missing Weather Data](theoretical-documentation/section-1-climate/chapter-1-2-atmospheric-water/1-2.6-sub-daily-precipitation-inputs.md)
  * [Chapter 1:3 Weather Generator](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/README.md)
    * [1:3.1 Precipitation](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.1-precipitation/README.md)
      * [1:3.1.1 Occurrence of Wet or Dry Day](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.1-precipitation/1-3.1.1-occurrence-of-wet-or-dry-day.md)
      * [1:3.1.2 Amount of Precipitation](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.1-precipitation/1-3.1.2-amount-of-precipitation.md)
    * [1:3.2 Maximum Half-Hour Rainfall](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.2-maximum-half-hour-rainfall/README.md)
      * [1:3.2.1 Monthly Maximum Half-Hour Rain](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.2-maximum-half-hour-rainfall/1-3.2.1-monthly-maximum-half-hour-rain.md)
      * [1:3.2.2 Daily Maximum Half-Hour Rain Value](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.2-maximum-half-hour-rainfall/1-3.2.2-daily-maximum-half-hour-rain-value.md)
    * [1:3.3 Distribution of Rainfall Within Day](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.3-distribution-of-rainfall-within-day/README.md)
      * [1:3.3.1 Normalized Intensity Distribution](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.3-distribution-of-rainfall-within-day/1-3.3.1-normalized-intensity-distribution.md)
      * [1:3.3.2 Generated Time to Peak Intensity](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.3-distribution-of-rainfall-within-day/1-3.3.2-generated-time-to-peak-intensity.md)
      * [1:3.3.3 Total Rainfall and Duration](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.3-distribution-of-rainfall-within-day/1-3.3.3-total-rainfall-and-duration.md)
    * [1:3.4 Solar Radiation & Temperature](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.4-solar-radiation-and-temperature/README.md)
      * [1:3.4.1 Daily Residuals](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.4-solar-radiation-and-temperature/1-3.4.1-daily-residuals.md)
      * [1:3.4.2 Generated Values](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.4-solar-radiation-and-temperature/1-3.4.2-generated-values.md)
      * [1:3.4.3 Adjustment for Clear/Overcast Conditions](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.4-solar-radiation-and-temperature/1-3.4.3-adjustment-for-clear-overcast-conditions/README.md)
        * [1:3.4.3.1 Maximum Temperature](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.4-solar-radiation-and-temperature/1-3.4.3-adjustment-for-clear-overcast-conditions/1-3.4.3.1-maximum-temperature.md)
        * [1:3.4.3.2 Solar Radiation](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.4-solar-radiation-and-temperature/1-3.4.3-adjustment-for-clear-overcast-conditions/1-3.4.3.2-solar-radiation.md)
    * [1:3.5 Relative Humidity](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.5-relative-humidity/README.md)
      * [1:3.5.1 Mean Monthly Relative Humidity](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.5-relative-humidity/1-3.5.1-mean-monthly-relative-humidity.md)
      * [1:3.5.2 Generated Daily Value](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.5-relative-humidity/1-3.5.2-generated-daily-value.md)
      * [1:3.5.3 Adjustment for Clear/Overcast Conditions](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.5-relative-humidity/1-3.5.3-adjustment-for-clear-overcast-conditions.md)
    * [1:3.6 Wind Speed](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.6-wind-speed.md)
    * [1:3.6a Measured Wind Speed and Height](theoretical-documentation/section-1-climate/chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md)
  * [Chapter 1:4 Climate Customization](theoretical-documentation/section-1-climate/chapter-1-4-climate-customization/README.md)
    * [1:4.1 Elevation Lapse Rates](theoretical-documentation/section-1-climate/chapter-1-4-climate-customization/1-4.1-elevation-lapse-rates.md)
    * [1:4.2 Climate Change](theoretical-documentation/section-1-climate/chapter-1-4-climate-customization/1-4.2-climate-change.md)
* [Section 2: Hydrology](theoretical-documentation/section-2-hydrology/README.md)
  * [Chapter 2:1 Surface Runoff](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/README.md)
    * [2:1.1 Runoff Volume: SCS Curve Number Procedure](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/README.md)
      * [2:1.1.1 SCS Curve Number](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/2-1.1.1-scs-curve-number/README.md)
        * [2:1.1.1.1 Soil Hydrologic Groups](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/2-1.1.1-scs-curve-number/2-1.1.1.1-soil-hydrologic-groups.md)
        * [2:1.1.1.2 Antecedent Soil Moisture Condition](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/2-1.1.1-scs-curve-number/2-1.1.1.2-antecedent-soil-moisture-condition.md)
        * [2:1.1.1.3 Retention Parameter](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/2-1.1.1-scs-curve-number/2-1.1.1.3-retention-parameter.md)
        * [2:1.1.1.4 Slope Adjustments](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/2-1.1.1-scs-curve-number/2-1.1.1.4-slope-adjustments.md)
    * [2:1.2 Runoff Volume: Green & Ampt Infiltration Method](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.2-runoff-volume-green-and-ampt-infiltration-method.md)
    * [2:1.3 Peak Runoff Rate](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/README.md)
      * [2:1.3.1 Time of Concentration](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.1-time-of-concentration/README.md)
        * [2:1.3.1.1 Overland Flow Time of Concentration](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.1-time-of-concentration/2-1.3.1.1-overland-flow-time-of-concentration.md)
        * [2:1.3.1.2 Channel Flow Time of Concentration](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.1-time-of-concentration/2-1.3.1.2-channel-flow-time-of-concentration.md)
      * [2:1.3.4 Peak Rate Options](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.4-peak-rate-options.md)
    * [2:1.4 Surface Runoff Lag](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md)
    * [2:1.5 Sub-daily Hydrographs and Unit Hydrograph](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.5-unit-hydrograph.md)
    * [2:1.6 Run-on and Landscape Routing](theoretical-documentation/section-2-hydrology/chapter-2-1-surface-runoff/2-1.6-landscape-run-on.md)
  * [Chapter 2:2 Evapotranspiration](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/README.md)
    * [2:2.1 Canopy Storage](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.1-canopy-storage.md)
    * [2:2.2 Potential Evapotranspiration](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/README.md)
      * [2:2.2.1 Penman-Monteith Method](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.1-penman-monteith-method/README.md)
        * [2:2.2.1.1 Soil Heat Flux](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.1-penman-monteith-method/2-2.2.1.1-soil-heat-flux.md)
        * [2:2.2.1.2 Aerodynamic Resistance](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.1-penman-monteith-method/2-2.2.1.2-aerodynamic-resistance.md)
        * [2:2.2.1.3 Canopy Resistance](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.1-penman-monteith-method/2-2.2.1.3-canopy-resistance.md)
        * [2:2.2.1.4 Combined Term](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.1-penman-monteith-method/2-2.2.1.4-combined-term.md)
      * [2:2.2.2 Priestley-Taylor Method](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.2-priestley-taylor-method.md)
      * [2:2.2.3 Hargreaves Method](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.3-hargreaves-method.md)
      * [2:2.2.4 Reading Measured or Estimated PET](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.2-potential-evapotranspiration/2-2.2.4-reading-measured-or-estimated-pet.md)
    * [2:2.3 Actual Evapotranspiration](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/README.md)
      * [2:2.3.1 Evaporation of Intercepted Rainfall](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.1-evaporation-of-intercepted-rainfall.md)
      * [2:2.3.2 Transpiration](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.2-transpiration.md)
      * [2:2.3.3 Sublimation and Evaporation from the Soil](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.3-sublimation-and-evaporation-from-the-soil/README.md)
        * [2:2.3.3.1 Sublimation](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.3-sublimation-and-evaporation-from-the-soil/2-2.3.3.1-sublimation.md)
        * [2:2.3.3.2 Soil Water Evaporation](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.3-sublimation-and-evaporation-from-the-soil/2-2.3.3.2-soil-water-evaporation.md)
      * [2:2.3.4 Evaporation from Ponded Water](theoretical-documentation/section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.4-evaporation-from-ponded-water.md)
  * [Chapter 2:3 Soil Water](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/README.md)
    * [2:3.1 Soil Structure](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.1-soil-structure.md)
    * [2:3.2 Percolation](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.2-percolation.md)
    * [2:3.3 Bypass Flow](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.3-bypass-flow.md)
    * [2:3.4 Perched Water Table](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.4-perched-water-table.md)
    * [2:3.5 Lateral Flow](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/README.md)
      * [2:3.5.1 Lateral Flow Lag](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md)
    * [2:3.6 Tile Drainage](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md)
    * [2:3.0 Soil Profile Initialization](theoretical-documentation/section-2-hydrology/chapter-2-3-soil-water/2-3.0-soil-profile-initialization.md)
  * [Chapter 2:4 Groundwater](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/README.md)
    * [2:4.1 Groundwater Systems](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.1-groundwater-systems.md)
    * [2:4.2 Shallow Aquifer](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/README.md)
      * [2:4.2.1 Recharge](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.1-recharge.md)
      * [2:4.2.2 Partitioning of Recharge Between Shallow and Deep Aquifer](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md)
      * [2:4.2.3 Groundwater/Base Flow](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md)
      * [2:4.2.4 Revap](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.4-revap.md)
      * [2:4.2.5 Pumping](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.5-pumping.md)
      * [2:4.2.6 Groundwater Height](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.6-groundwater-height.md)
    * [2:4.3 Deep Aquifer](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-deep-aquifer.md)
    * [2:4.4 Gridded Groundwater (gwflow)](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-gwflow/README.md)
      * [Grid, Water Balance and Lateral Flow](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-gwflow/2-4.3.1-flow-equations.md)
      * [Recharge, Groundwater ET and Soil Exchange](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-gwflow/2-4.3.2-recharge-et.md)
      * [Exchange with Channels, Water Bodies and Drains](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-gwflow/2-4.3.3-surface-water-exchange.md)
      * [Pumping, Canals and Recharge Ponds](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-gwflow/2-4.3.4-pumping-canals-ponds.md)
      * [Solute and Heat Transport](theoretical-documentation/section-2-hydrology/chapter-2-4-groundwater/2-4.3-gwflow/2-4.3.5-solute-heat.md)
* [Section 3: Nutrients, Pesticides and Constituents](theoretical-documentation/section-3-nutrients-pesticides/README.md)
  * [Chapter 3:1 Nitrogen](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/README.md)
    * [3:1.1 Nitrogen Cycle in the Soil](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/README.md)
      * [3:1.1.1 Initialization of Soil Nitrogen Levels](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md)
    * [3:1.2 Mineralization & Decomposition / Immobilization](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md)
      * [3:1.2.1 Humus Mineralization](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md)
      * [3:1.2.2 Residue Decomposition & Mineralization](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md)
    * [3:1.3 Nitrification & Ammonia Volatilization](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.3-nitrification-and-ammonia-volatilization.md)
    * [3:1.4 Denitrification](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.4-denitrification.md)
    * [3:1.5 Atmospheric Deposition](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.5-atmospheric-deposition/README.md)
      * [3:1.5.1 Nitrogen in Rainfall](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.5-atmospheric-deposition/3-1.5.1-nitrogen-in-rainfall.md)
      * [3:1.5.2 Nitrogen Dry Deposition](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.5-atmospheric-deposition/3-1.5.2-nitrogen-dry-deposition.md)
    * [3:1.6 Fixation](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.6-fixation.md)
    * [3:1.7 Upward Movement of Nitrate in Water](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.7-upward-movement-of-nitrate-in-water.md)
    * [3:1.8 Leaching](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.8-leaching.md)
    * [3:1.9 Nitrate in the Shallow Aquifer](theoretical-documentation/section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.9-nitrate-in-the-shallow-aquifer.md)
  * [Phosphorus](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/README.md)
    * [Phosphorus Cycle](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/phosphorus-cycle/README.md)
      * [Initialization of Soil Phosphorus Levels](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/phosphorus-cycle/initialization-of-soil-phosphorus-levels.md)
    * [Mineralization & Decomposition / Immobilization](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/mineralization-and-decomposition-immobilization/README.md)
      * [Humus Mineralization](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/mineralization-and-decomposition-immobilization/humus-mineralization.md)
      * [Residue Decomposition & Mineralization](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/mineralization-and-decomposition-immobilization/residue-decomposition-and-mineralization.md)
    * [Sorption of Inorganic P](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/sorption-of-inorganic-p.md)
    * [Leaching](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/leaching.md)
    * [Phosphorus in the Shallow Aquifer](theoretical-documentation/section-3-nutrients-pesticides/phosphorus/phosphorus-in-the-shallow-aquifer.md)
  * [Pesticides](theoretical-documentation/section-3-nutrients-pesticides/pesticides/README.md)
    * [Wash-off](theoretical-documentation/section-3-nutrients-pesticides/pesticides/wash-off.md)
    * [Degradation](theoretical-documentation/section-3-nutrients-pesticides/pesticides/degradation.md)
    * [Leaching](theoretical-documentation/section-3-nutrients-pesticides/pesticides/leaching.md)
    * [Pesticide Plant Uptake and Profile Totals](theoretical-documentation/section-3-nutrients-pesticides/pesticides/plant-uptake.md)
  * [Bacteria](theoretical-documentation/section-3-nutrients-pesticides/bacteria/README.md)
    * [Wash-off](theoretical-documentation/section-3-nutrients-pesticides/bacteria/wash-off.md)
    * [Bacteria Die-off/Re-growth](theoretical-documentation/section-3-nutrients-pesticides/bacteria/bacteria-die-off-re-growth.md)
    * [Leaching](theoretical-documentation/section-3-nutrients-pesticides/bacteria/leaching.md)
  * [Carbon](theoretical-documentation/section-3-nutrients-pesticides/carbon/README.md)
    * [Sub-model Description](theoretical-documentation/section-3-nutrients-pesticides/carbon/sub-model-description.md)
    * [Changes from previous version](theoretical-documentation/section-3-nutrients-pesticides/carbon/changes-from-previous-version.md)
    * [Analytical Solutions](theoretical-documentation/section-3-nutrients-pesticides/carbon/analytical-solutions.md)
    * [Surface Residue, Tillage and Biological Mixing (Carbon)](theoretical-documentation/section-3-nutrients-pesticides/carbon/surface-residue-and-tillage-mixing.md)
  * [Salinity](theoretical-documentation/section-3-nutrients-pesticides/salinity/README.md)
    * [Soil Salt Equilibrium Chemistry](theoretical-documentation/section-3-nutrients-pesticides/salinity/soil-chemistry.md)
    * [Inputs, Uptake and Transport](theoretical-documentation/section-3-nutrients-pesticides/salinity/salt-transport.md)
    * [Aquifers, Water Bodies, Channels and Balance](theoretical-documentation/section-3-nutrients-pesticides/salinity/aquifer-water-bodies.md)
    * [Salinity Effect on Plants](theoretical-documentation/section-3-nutrients-pesticides/salinity/salinity-stress.md)
  * [Other Constituents (Se, B and user constituents)](theoretical-documentation/section-3-nutrients-pesticides/constituents/README.md)
    * [Soil Reactions and Sorption](theoretical-documentation/section-3-nutrients-pesticides/constituents/soil-reactions-sorption.md)
    * [Inputs, Uptake and Transport](theoretical-documentation/section-3-nutrients-pesticides/constituents/transport.md)
    * [Aquifers, Water Bodies and Balance](theoretical-documentation/section-3-nutrients-pesticides/constituents/aquifer-water-bodies.md)
* [Section 4: Erosion](theoretical-documentation/section-4-erosion/README.md)
  * [Sediment](theoretical-documentation/section-4-erosion/sediment/README.md)
    * [MUSLE](theoretical-documentation/section-4-erosion/sediment/musle/README.md)
      * [Soil Erodibility Factor](theoretical-documentation/section-4-erosion/sediment/musle/soil-erodibility-factor.md)
      * [Cover and Management Factor](theoretical-documentation/section-4-erosion/sediment/musle/cover-and-management-factor.md)
      * [Support Practice Factor](theoretical-documentation/section-4-erosion/sediment/musle/support-practice-factor.md)
      * [Topographic Factor](theoretical-documentation/section-4-erosion/sediment/musle/topographic-factor.md)
      * [Coarse Fragment Factor](theoretical-documentation/section-4-erosion/sediment/musle/coarse-fragment-factor.md)
    * [USLE](theoretical-documentation/section-4-erosion/sediment/usle/README.md)
      * [Rainfall Erodibility Index](theoretical-documentation/section-4-erosion/sediment/usle/rainfall-erodibility-index.md)
    * [Snow Cover Effects](theoretical-documentation/section-4-erosion/sediment/snow-cover-effects.md)
    * [Sediment Lag in Surface Runoff](theoretical-documentation/section-4-erosion/sediment/sediment-lag-in-surface-runoff.md)
    * [Sediment in Lateral & Groundwater Flow](theoretical-documentation/section-4-erosion/sediment/sediment-in-lateral-and-groundwater-flow.md)
    * [Sub-daily Splash and Overland Erosion](theoretical-documentation/section-4-erosion/sediment/sub-daily-erosion.md)
  * [Nutrient Transport](theoretical-documentation/section-4-erosion/nutrient-transport/README.md)
    * [Nitrate Movement](theoretical-documentation/section-4-erosion/nutrient-transport/nitrate-movement.md)
    * [Organic N in Surface Runoff](theoretical-documentation/section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md)
      * [Enrichment Ratio](theoretical-documentation/section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md)
    * [Soluble Phosphorus Movement](theoretical-documentation/section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md)
    * [Organic & Mineral P Attached to Sediment in Surface Runoff](theoretical-documentation/section-4-erosion/nutrient-transport/organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md)
      * [Enrichment Ratio](theoretical-documentation/section-4-erosion/nutrient-transport/organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md)
    * [Nutrient Lag in Surface Runoff and Lateral Flow](theoretical-documentation/section-4-erosion/nutrient-transport/nutrient-lag-in-surface-runoff-and-lateral-flow.md)
  * [Pesticide Transport](theoretical-documentation/section-4-erosion/pesticide-transport/README.md)
    * [Phase Distribution of Pesticide](theoretical-documentation/section-4-erosion/pesticide-transport/phase-distribution-of-pesticide.md)
    * [Movement of Soluble Pesticide](theoretical-documentation/section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md)
    * [Transport of Sorbed Pesticide](theoretical-documentation/section-4-erosion/pesticide-transport/transport-of-sorbed-pesticide/README.md)
      * [Enrichment Ratio](theoretical-documentation/section-4-erosion/pesticide-transport/transport-of-sorbed-pesticide/enrichment-ratio.md)
  * [Bacteria Transport](theoretical-documentation/section-4-erosion/bacteria-transport/README.md)
    * [Bacteria in Surface Runoff](theoretical-documentation/section-4-erosion/bacteria-transport/bacteria-in-surface-runoff.md)
    * [Bacteria Attached to Sediment in Surface Runoff](theoretical-documentation/section-4-erosion/bacteria-transport/bacteria-attached-to-sediment-in-surface-runoff/README.md)
      * [Enrichment Ratio](theoretical-documentation/section-4-erosion/bacteria-transport/bacteria-attached-to-sediment-in-surface-runoff/enrichment-ratio.md)
  * [Water Quality Parameters](theoretical-documentation/section-4-erosion/water-quality-parameters/README.md)
    * [Algae](theoretical-documentation/section-4-erosion/water-quality-parameters/algae.md)
    * [Carbonaceous Biological Oxygen Demand](theoretical-documentation/section-4-erosion/water-quality-parameters/carbonaceous-biological-oxygen-demand/README.md)
      * [Enrichment Ratio](theoretical-documentation/section-4-erosion/water-quality-parameters/carbonaceous-biological-oxygen-demand/enrichment-ratio.md)
    * [Dissolved Oxygen](theoretical-documentation/section-4-erosion/water-quality-parameters/dissolved-oxygen/README.md)
      * [Oxygen Saturation Concentration](theoretical-documentation/section-4-erosion/water-quality-parameters/dissolved-oxygen/oxygen-saturation-concentration.md)
* [Section 5: Land Cover/Plant](theoretical-documentation/section-5-land-cover-plant/README.md)
  * [Growth Cycle](theoretical-documentation/section-5-land-cover-plant/growth-cycle/README.md)
    * [Heat Units](theoretical-documentation/section-5-land-cover-plant/growth-cycle/heat-units/README.md)
      * [Heat Unit Scheduling](theoretical-documentation/section-5-land-cover-plant/growth-cycle/heat-units/heat-unit-scheduling.md)
    * [Dormancy](theoretical-documentation/section-5-land-cover-plant/growth-cycle/dormancy.md)
    * [Plant Types](theoretical-documentation/section-5-land-cover-plant/growth-cycle/plant-types.md)
    * [Moisture-triggered Growth and Transplants](theoretical-documentation/section-5-land-cover-plant/growth-cycle/moisture-triggered-growth-and-transplants.md)
  * [Optimal Growth](theoretical-documentation/section-5-land-cover-plant/optimal-growth/README.md)
    * [Potential Growth](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/README.md)
      * [Biomass Production](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/biomass-production/README.md)
        * [Impact of Climate on Radiation-Use Efficiency](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/biomass-production/impact-of-climate-on-radiation-use-efficiency.md)
        * [Modification of Biomass Calculation for Trees](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/biomass-production/modification-of-biomass-calculation-for-trees.md)
      * [Canopy Cover and Height](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/canopy-cover-and-height.md)
      * [Root Development](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/root-development.md)
      * [Maturity](theoretical-documentation/section-5-land-cover-plant/optimal-growth/potential-growth/maturity.md)
    * [Water Uptake by Plants](theoretical-documentation/section-5-land-cover-plant/optimal-growth/water-uptake-by-plants/README.md)
      * [Impact of Low Soil Water Content](theoretical-documentation/section-5-land-cover-plant/optimal-growth/water-uptake-by-plants/impact-of-low-soil-water-content.md)
      * [Actual Water Uptake](theoretical-documentation/section-5-land-cover-plant/optimal-growth/water-uptake-by-plants/actual-water-uptake.md)
    * [Nutrient Uptake by Plants](theoretical-documentation/section-5-land-cover-plant/optimal-growth/nutrient-uptake-by-plants/README.md)
      * [Nitrogen Uptake](theoretical-documentation/section-5-land-cover-plant/optimal-growth/nutrient-uptake-by-plants/nitrogen-uptake/README.md)
        * [Nitrogen Fixation](theoretical-documentation/section-5-land-cover-plant/optimal-growth/nutrient-uptake-by-plants/nitrogen-uptake/nitrogen-fixation.md)
      * [Phosphorus Uptake](theoretical-documentation/section-5-land-cover-plant/optimal-growth/nutrient-uptake-by-plants/phosphorus-uptake.md)
    * [Crop Yield](theoretical-documentation/section-5-land-cover-plant/optimal-growth/crop-yield.md)
    * [Plant Community Competition](theoretical-documentation/section-5-land-cover-plant/optimal-growth/plant-community-competition.md)
    * [Biomass Partitioning, Turnover and Mortality](theoretical-documentation/section-5-land-cover-plant/optimal-growth/biomass-partitioning-and-turnover.md)
  * [Actual Growth](theoretical-documentation/section-5-land-cover-plant/actual-growth/README.md)
    * [Growth Constraints](theoretical-documentation/section-5-land-cover-plant/actual-growth/growth-constraints/README.md)
      * [Water Stress](theoretical-documentation/section-5-land-cover-plant/actual-growth/growth-constraints/water-stress.md)
      * [Temperature Stress](theoretical-documentation/section-5-land-cover-plant/actual-growth/growth-constraints/temperature-stress.md)
      * [Nitrogen Stress](theoretical-documentation/section-5-land-cover-plant/actual-growth/growth-constraints/nitrogen-stress.md)
      * [Phosphorus Stress](theoretical-documentation/section-5-land-cover-plant/actual-growth/growth-constraints/phosphorus-stress.md)
      * [Aeration and Salinity Stress](theoretical-documentation/section-5-land-cover-plant/actual-growth/growth-constraints/aeration-and-salinity-stress.md)
    * [Actual Growth](theoretical-documentation/section-5-land-cover-plant/actual-growth/actual-growth/README.md)
    * [Actual Yield](theoretical-documentation/section-5-land-cover-plant/actual-growth/actual-yield/README.md)
      * [Harvest Index Override](theoretical-documentation/section-5-land-cover-plant/actual-growth/actual-yield/harvest-index-override.md)
      * [Harvest Efficiency](theoretical-documentation/section-5-land-cover-plant/actual-growth/actual-yield/harvest-efficiency.md)
* [Section 6: Management Practices](theoretical-documentation/section-6-management-practices/README.md)
  * [General Management](theoretical-documentation/section-6-management-practices/general-management/README.md)
    * [Planting/Beginning of Growing Season](theoretical-documentation/section-6-management-practices/general-management/planting-beginning-of-growing-season.md)
    * [Harvest Operation](theoretical-documentation/section-6-management-practices/general-management/harvest-operation.md)
    * [Grazing Operation](theoretical-documentation/section-6-management-practices/general-management/grazing-operation.md)
    * [Harvest & Kill Operation](theoretical-documentation/section-6-management-practices/general-management/harvest-and-kill-operation.md)
    * [Kill/End of Growing Season](theoretical-documentation/section-6-management-practices/general-management/kill-end-of-growing-season.md)
    * [Tillage](theoretical-documentation/section-6-management-practices/general-management/tillage/README.md)
      * [Biological Mixing](theoretical-documentation/section-6-management-practices/general-management/tillage/biological-mixing.md)
    * [Fertilizer Application](theoretical-documentation/section-6-management-practices/general-management/fertilizer-application.md)
    * [Auto-Application of Fertilizer](theoretical-documentation/section-6-management-practices/general-management/auto-application-of-fertilizer.md)
    * [Pesticide Application](theoretical-documentation/section-6-management-practices/general-management/pesticide-application.md)
    * [Burn Operation](theoretical-documentation/section-6-management-practices/general-management/burn-operation.md)
    * [Paddy Irrigation, Puddling and Weirs](theoretical-documentation/section-6-management-practices/general-management/paddy-operations.md)
  * [Water Management](theoretical-documentation/section-6-management-practices/water-management/README.md)
    * [Irrigation](theoretical-documentation/section-6-management-practices/water-management/irrigation/README.md)
      * [Manual Application of Irrigation](theoretical-documentation/section-6-management-practices/water-management/irrigation/manual-application-of-irrigation.md)
      * [Auto-Application of Irrigation](theoretical-documentation/section-6-management-practices/water-management/irrigation/auto-application-of-irrigation.md)
    * [Impounded/Depressional Areas](theoretical-documentation/section-6-management-practices/water-management/impounded-depressional-areas.md)
    * [Water Transfer](theoretical-documentation/section-6-management-practices/water-management/water-transfer.md)
    * [Point Source Loadings](theoretical-documentation/section-6-management-practices/water-management/point-source-loadings.md)
    * [Water Allocation Balance and Conveyance Losses](theoretical-documentation/section-6-management-practices/water-management/water-allocation-balance.md)
  * [Urban Areas](theoretical-documentation/section-6-management-practices/urban-areas/README.md)
    * [Characteristics of Urban Areas](theoretical-documentation/section-6-management-practices/urban-areas/characteristics-of-urban-areas.md)
    * [Surface Runoff from Urban Areas](theoretical-documentation/section-6-management-practices/urban-areas/surface-runoff-from-urban-areas.md)
    * [USGS Regression Equations](theoretical-documentation/section-6-management-practices/urban-areas/usgs-regression-equations.md)
    * [Build Up/Wash Off](theoretical-documentation/section-6-management-practices/urban-areas/build-up-wash-off/README.md)
      * [Street Cleaning](theoretical-documentation/section-6-management-practices/urban-areas/build-up-wash-off/street-cleaning.md)
  * [Septic Systems](theoretical-documentation/section-6-management-practices/septic-systems/README.md)
    * [Biozone Algorithm](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/README.md)
      * [Buildup of Live Bacterial Biomass](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/buildup-of-live-bacterial-biomass.md)
      * [Fate and Transport of Bacterial Biomass](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/fate-and-transport-of-bacterial-biomass.md)
      * [Field Capacity](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/field-capacity.md)
      * [Clogging Effect on Hydraulic Conductivity](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/clogging-effect-on-hydraulic-conductivity.md)
      * [Soil Moisture and Percolation](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/soil-moisture-and-percolation.md)
      * [Nitrogen, BOD, Fecal Coliform](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/nitrogen-bod-fecal-coliform.md)
      * [Phosphorus Removal](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/phosphorus-removal.md)
      * [Model Assumptions](theoretical-documentation/section-6-management-practices/septic-systems/biozone-algorithm/model-assumptions.md)
    * [Integration of Biozone Algorithm](theoretical-documentation/section-6-management-practices/septic-systems/integration-of-biozone-algorithm/README.md)
      * [Simulating Active and Failing Systems](theoretical-documentation/section-6-management-practices/septic-systems/integration-of-biozone-algorithm/simulating-active-and-failing-systems.md)
  * [Filter Strips and Grassed Waterways](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/README.md)
    * [Filter Strips](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/README.md)
      * [Empirical Model Development](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/empirical-model-development.md)
      * [Sediment Reduction Model](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/sediment-reduction-model.md)
      * [Nutrient Reduction Models](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/nutrient-reduction-models/README.md)
        * [Total Nitrogen](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/nutrient-reduction-models/total-nitrogen.md)
        * [Nitrate Nitrogen](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/nutrient-reduction-models/nitrate-nitrogen.md)
        * [Total Phosphorus](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/nutrient-reduction-models/total-phosphorus.md)
        * [Soluble Phosphorus](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/nutrient-reduction-models/soluble-phosphorus.md)
      * [VFS SWAT+ Model Structure](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/vfs-model-structure.md)
    * [Grassed Waterways](theoretical-documentation/section-6-management-practices/filter-strips-and-grassed-waterways/grassed-waterways.md)
  * [Fixed-efficiency BMPs](theoretical-documentation/section-6-management-practices/conservation-practices/bmp-efficiencies.md)
  * [Structural Practices and Drainage Water Management](theoretical-documentation/section-6-management-practices/conservation-practices/structural-practices.md)
* [Section 7: Main Channel Processes](theoretical-documentation/section-7-main-channel-processes/README.md)
  * [Water Routing](theoretical-documentation/section-7-main-channel-processes/water-routing/README.md)
    * [Channel Characteristics](theoretical-documentation/section-7-main-channel-processes/water-routing/channel-characteristics.md)
    * [Flow Rate and Velocity](theoretical-documentation/section-7-main-channel-processes/water-routing/flow-rate-and-velocity.md)
    * [Variable Storage Routing Method](theoretical-documentation/section-7-main-channel-processes/water-routing/variable-storage-routing-method.md)
    * [Muskingum Routing Method](theoretical-documentation/section-7-main-channel-processes/water-routing/muskingum-routing-method.md)
    * [Transmission Losses](theoretical-documentation/section-7-main-channel-processes/water-routing/transmission-losses.md)
    * [Evaporation Losses](theoretical-documentation/section-7-main-channel-processes/water-routing/evaporation-losses.md)
    * [Channel Water Balance](theoretical-documentation/section-7-main-channel-processes/water-routing/channel-water-balance.md)
    * [Floodplain Storage, Inundation and Wetland Filling](theoretical-documentation/section-7-main-channel-processes/water-routing/floodplain-exchange.md)
    * [Stream Water Temperature](theoretical-documentation/section-7-main-channel-processes/water-routing/stream-temperature.md)
    * [Aquifer-Channel Linkage](theoretical-documentation/section-7-main-channel-processes/water-routing/aquifer-channel-linkage.md)
  * [Sediment Routing](theoretical-documentation/section-7-main-channel-processes/sediment-routing/README.md)
    * [Sediment Routing In Stream Channels](theoretical-documentation/section-7-main-channel-processes/sediment-routing/sediment-routing-in-stream-channels/README.md)
    * [Bank Erosion, Bed Erosion and Floodplain Deposition](theoretical-documentation/section-7-main-channel-processes/sediment-routing/bank-bed-erosion-and-floodplain-deposition.md)
  * [In-Stream Nutrient Processes](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/README.md)
    * [Algae](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/algae/README.md)
      * [Chlorophyll a](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/algae/chlorophyll-a.md)
      * [Algal Growth](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/algae/algal-growth/README.md)
        * [Local Specific Growth Rate of Algae](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/algae/algal-growth/local-specific-growth-rate-of-algae.md)
        * [Local Respiration Rate of Algae](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/algae/algal-growth/local-respiration-rate-of-algae.md)
        * [Local Settling Rate of Algae](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/algae/algal-growth/local-settling-rate-of-algae.md)
    * [Nitrogen Cycle](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/nitrogen-cycle/README.md)
      * [Organic Nitrogen](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/nitrogen-cycle/organic-nitrogen.md)
      * [Ammonium](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/nitrogen-cycle/ammonium.md)
      * [Nitrite](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/nitrogen-cycle/nitrite.md)
      * [Nitrate](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/nitrogen-cycle/nitrate.md)
    * [Phosphorus Cycle](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/phosphorus-cycle/README.md)
      * [Organic Phosphorus](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/phosphorus-cycle/organic-phosphorus.md)
      * [Inorganic/Soluble Phosphorus](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/phosphorus-cycle/inorganic-soluble-phosphorus.md)
    * [Carbonaceous Biological Oxygen Demand](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/carbonaceous-biological-oxygen-demand.md)
    * [Oxygen](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/oxygen/README.md)
      * [Oxygen Saturation Concentration](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/oxygen/oxygen-saturation-concentration.md)
      * [Reaeration](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/oxygen/reaeration/README.md)
        * [Reaeration By Fickian Diffusion](theoretical-documentation/section-7-main-channel-processes/in-stream-nutrient-processes/oxygen/reaeration/reaeration-by-fickian-diffusion.md)
  * [In-Stream Pesticide Transformations](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/README.md)
    * [Pesticide In The Water](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-water/README.md)
      * [Solid-Liquid Partitioning](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-water/solid-liquid-partitioning.md)
      * [Degradation](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-water/degradation.md)
      * [Volatilization](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-water/volatilization.md)
      * [Settling](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-water/settling.md)
      * [Outflow](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-water/outflow.md)
    * [Pesticide In The Sediment](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-sediment/README.md)
      * [Solid-Liquid Partitioning](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-sediment/solid-liquid-partitioning.md)
      * [Degradation](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-sediment/degradation.md)
      * [Resuspension](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-sediment/resuspension.md)
      * [Diffusion](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-sediment/diffusion.md)
      * [Burial](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/pesticide-in-the-sediment/burial.md)
    * [Mass Balance](theoretical-documentation/section-7-main-channel-processes/in-stream-pesticide-transformations/mass-balance.md)
  * [Bacteria Routing](theoretical-documentation/section-7-main-channel-processes/bacteria-routing/README.md)
    * [Bacteria Decay](theoretical-documentation/section-7-main-channel-processes/bacteria-routing/bacteria-decay.md)
* [Section 8: Water Bodies](theoretical-documentation/section-8-water-bodies/README.md)
  * [Impoundment Water Routing](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/README.md)
    * [Reservoirs](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/README.md)
      * [Surface Area](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/surface-area.md)
      * [Precipitation](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/precipitation.md)
      * [Evaporation](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/evaporation.md)
      * [Seepage](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/seepage.md)
      * [Release (Decision Tables)](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/outflow/README.md)
        * [Measured Daily Outflow](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/outflow/measured-daily-outflow.md)
        * [Average Annual Release Rate For Uncontrolled Reservoir](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/outflow/average-annual-release-rate-for-uncontrolled-reservoir.md)
        * [Target Release For Controlled Reservoir](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/reservoirs/outflow/target-release-for-controlled-reservoir.md)
    * [Wetlands and Paddies](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md)
      * [Surface Area](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/surface-area.md)
      * [Precipitation](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/precipitation.md)
      * [Inflow](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/inflow.md)
      * [Evaporation](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/evaporation.md)
      * [Seepage](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/seepage.md)
      * [Outflow](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/README.md)
        * [Wetland Outflow](theoretical-documentation/section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/wetland-outflow.md)
  * [Sediment In Water Bodies](theoretical-documentation/section-8-water-bodies/sediment-in-water-bodies/README.md)
    * [Mass Balance](theoretical-documentation/section-8-water-bodies/sediment-in-water-bodies/mass-balance.md)
    * [Settling](theoretical-documentation/section-8-water-bodies/sediment-in-water-bodies/settling.md)
    * [Sediment Outflow](theoretical-documentation/section-8-water-bodies/sediment-in-water-bodies/sediment-outflow.md)
  * [Nutrients In Water Bodies](theoretical-documentation/section-8-water-bodies/nutrients-in-water-bodies/README.md)
    * [Nutrient Transformations](theoretical-documentation/section-8-water-bodies/nutrients-in-water-bodies/nutrient-transformations.md)
    * [Total Balance](theoretical-documentation/section-8-water-bodies/nutrients-in-water-bodies/total-balance.md)
    * [Eutrophication](theoretical-documentation/section-8-water-bodies/nutrients-in-water-bodies/eutrophication/README.md)
  * [Pesticides In Water Bodies](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/README.md)
    * [Pesticide In The Water](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-water/README.md)
      * [Solid-Liquid Partitioning](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-water/solid-liquid-partitioning.md)
      * [Degradation](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-water/degradation.md)
      * [Volatilization](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-water/volatilization.md)
      * [Settling](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-water/settling.md)
      * [Outflow](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-water/outflow.md)
    * [Pesticide In The Sediment](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-sediment/README.md)
      * [Solid-Liquid Partitioning](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-sediment/solid-liquid-partitioning.md)
      * [Degradation](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-sediment/degradation.md)
      * [Resuspension](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-sediment/resuspension.md)
      * [Diffusion](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-sediment/diffusion.md)
      * [Burial](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/pesticide-in-the-sediment/burial.md)
    * [Mass Balance](theoretical-documentation/section-8-water-bodies/pesticides-in-water-bodies/mass-balance.md)
* [References](theoretical-documentation/references.md)
```

## Legacy-to-new mapping

### By chapter

| Legacy section / equations | New location | Status |
| --- | --- | --- |
| 1:1.1-1:1.3 (`untitled/`) | 1:1 Energy (`chapter-1-1-energy/`) | Kept; 1:1.3.2 hourly air temperature retired |
| 1:1:4 wind speed | 1:3.6a beside wind generation | Moved |
| 1:2-1:3 | Same | Kept; mixed-exponential precipitation and part of radiation generation corrected |
| 1:4.1 elevation bands (1:4.1.x) | 1:4.1 elevation lapse rates | Band equations retired into legacy note |
| 2:1.3 peak rate (2:1.3.x) | 2:1.3 | NRCS peak-rate factor is default; rational-type formula is option `sed_det=1`; intensity and runoff-coefficient pages folded |
| 2:1.5 transmission losses (2:1.5.x) | 7 water routing, transmission losses | Retired on the land side |
| 2:4 groundwater (2:4.x) | 2:4 (`2:4.1`–`2:4.3` 1-D aquifers, `2:4.4` 2-D `gwflow`) | Rewritten around 1-D aquifer objects; 2-D `gwflow` added as `2-4.3-gwflow/` |
| 3:1-3:4 | Same | Residue, initialization, P sorption options rewritten |
| 3:5 carbon | Same, plus mixing/residue page | Verify against changed `cbn_*` |
| Salinity & Constituents (new) | Section 3 (`salinity/`, `constituents/`) | Added as new chapters under Section 3 |
| 4:x | Same | Pathogen and pesticide lag retired; C factor rewritten |
| 5:x | Same, plus community and partitioning pages | Biomass override retired |
| 6:1 management | Same | Auto operations link to `io-docs/introduction-1/decision-tables/`; continuous fertilizer retired |
| 6:2 water management | Same; tile drainage to 2:3.6 | Consumptive use folded; Water Allocation Balance/Loss page added linking to `io-docs/introduction-1/water-allocation/` |
| 7:1 water routing | 7 water routing | Rewritten for `sd_channel`; bank storage retired |
| 7:2 sediment routing | 7 sediment routing | Bagnold, physics-based, cover, erodibility, downcutting retired |
| 7:3-7:5 | Same | In-stream nutrients rewritten; sediment pathogens, metals, dam reaeration retired |
| 8:1.3 potholes (8:1.3.x) | 8 wetlands and paddies | Retired |
| 8:1.2 ponds/wetlands | 8 wetlands and paddies | Pond outflow retired |
| 8:1.1 reservoirs | Same | Release rules link to `io-docs/introduction-1/decision-tables/res_rel.dtl/` |
| 8:3-8:5 | Same | Chlorophyll correlation and water-body pathogens retired |

### Retired and moved pages

| Row | Existing page | Equation numbers on page | New location |
| --- | --- | --- | --- |
| T033 | `section-1-climate/chapter-1-4-climate-customization/1-4.1-elevation-bands.md` | 1:4.1.1 to 1:4.1.8 (referenced) | `section-1-climate/chapter-1-4-climate-customization/1-4.1-elevation-lapse-rates.md` |
| T036 | `section-1-climate/untitled/1-1-4-wind-speed.md` | 1:1.4.1 to 1:1.4.2 (referenced) | `section-1-climate/chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md` |
| T038 | `section-1-climate/untitled/1-1.3-temperature/1-1.3.2-hourly-air-temperature.md` | 1:1.3.1 to 1:1.3.2 (referenced) | Removed |
| T064 | `section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.3-rainfall-intensity.md` | 2:1.3.3 to 2:1.3.19 (referenced) | Removed |
| T065 | `section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.4-modified-rational-formula.md` | 2:1.3.1 to 2:1.3.20 (referenced) | `section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.4-peak-rate-options.md` |
| T066 | `section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2.1.3.2-runoff-coefficient.md` | 2:1.3.15 | Removed |
| T069 | `section-2-hydrology/chapter-2-1-surface-runoff/2-1.5-transmission-losses.md` | 2:1.5.1 to 2:1.5.9 (referenced) | Removed |
| T093 | `section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.4.1-lateral-flow-lag.md` | 2:3.4.1 to 2:3.5.12 (referenced) | `section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md` |
| T148 | `section-4-erosion/bacteria-transport/bacteria-lag-in-surface-runoff.md` | 4:4.3.1 to 4:4.3.4 (referenced) | Removed |
| T159 | `section-4-erosion/pesticide-transport/pesticide-lag-in-surface-runoff-and-lateral-flow.md` | 4:3.4.1 to 4:3.4.3 (referenced) | Removed |
| T184 | `section-5-land-cover-plant/actual-growth/actual-growth/biomass-override.md` | 5:2.1.2 to 5:3.2.4 (referenced) | Removed |
| T224 | `section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/vfs-swat+-model-structure.md` | 6:5.1.7 to 6:5.1.8 (referenced) | `section-6-management-practices/filter-strips-and-grassed-waterways/filter-strips/vfs-model-structure.md` |
| T228 | `section-6-management-practices/general-management/continuous-application-of-fertilizer.md` | - | Removed |
| T257 | `section-6-management-practices/water-management/consumptive-water-use.md` | - | Removed |
| T263 | `section-6-management-practices/water-management/tile-drainage.md` | 6:2.2.1 | `section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md` |
| T268 | `section-7-main-channel-processes/bacteria-routing/bacteria-sediment.md` | 7:5.2.1 to 7:5.2.8 (referenced) | Removed |
| T269 | `section-7-main-channel-processes/heavy-metal-routing.md` | - | Removed |
| T287 | `section-7-main-channel-processes/in-stream-nutrient-processes/oxygen/reaeration/reaeration-by-turbulent-flow-over-a-dam.md` | 7:3.5.10 to 7:3.5.12 (referenced) | Removed |
| T306 | `section-7-main-channel-processes/sediment-routing/channel-cover-factor.md` | - | Removed |
| T307 | `section-7-main-channel-processes/sediment-routing/channel-downcutting-and-widening.md` | 7:2.5.1 to 7:2.5.4 (referenced) | Removed |
| T308 | `section-7-main-channel-processes/sediment-routing/channel-erodibility-factor.md` | 7:2.3.1 | Removed |
| T309 | `section-7-main-channel-processes/sediment-routing/landscape-contribution-to-subbasin-routing-reach.md` | 7:2.1.1 to 7:2.1.5 (referenced) | Removed |
| T311 | `section-7-main-channel-processes/sediment-routing/sediment-routing-in-stream-channels/physics-based-approach-for-channel-erosion.md` | 7:2.2.8 to 7:2.2.35 (referenced) | Removed |
| T312 | `section-7-main-channel-processes/sediment-routing/sediment-routing-in-stream-channels/simplified-bagnold-equation-default-method.md` | 7:2.2.1 to 7:2.2.11 (referenced) | Removed |
| T314 | `section-7-main-channel-processes/water-routing/bank-storage.md` | 7:1.7.1 to 7:1.7.5 (referenced) | Removed |
| T323 | `section-8-water-bodies/bacteria-in-water-bodies/README.md` | - | Removed |
| T324 | `section-8-water-bodies/bacteria-in-water-bodies/bacteria-decay.md` | 8:5.1.1 to 8:5.1.4 (referenced) | Removed |
| T326 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/README.md` | 8:1.3.1 | Removed |
| T327 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/evaporation.md` | 8:1.3.5 to 8:1.3.6 (referenced) | Removed |
| T328 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/inflow.md` | 8:1.3.4 | Removed |
| T329 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/outflow/README.md` | - | Removed |
| T330 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/outflow/overflow.md` | 8:1.3.10 | Removed |
| T331 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/outflow/release-operation.md` | 8:1.3.11 | Removed |
| T332 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/outflow/tile-flow.md` | 8:1.3.12 to 8:1.3.13 (referenced) | Removed |
| T333 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/precipitation.md` | 8:1.3.3 | Removed |
| T334 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/seepage.md` | 8:1.3.7 to 8:1.3.9 (referenced) | Removed |
| T335 | `section-8-water-bodies/impoundment-water-routing/depressions-potholes/surface-area.md` | 8:1.3.2 | Removed |
| T340 | `section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/pond-outflow.md` | 8:1.2.11 to 8:1.2.13 (referenced) | Removed |
| T350 | `section-8-water-bodies/impoundment-water-routing/reservoirs/outflow/measured-monthly-outflow.md` | 8:1.1.8 | Removed |
| T357 | `section-8-water-bodies/nutrients-in-water-bodies/eutrophication/phosphorus-chlorophyll-a-correlations.md` | 8:3.3.1 to 8:3.3.2 (referenced) | Removed |

Pages under `section-1-climate/untitled/` that only change folder are not listed.

## Authoring waves

Counts are pages to author or verify; "Retire" pages are removed in the same wave that updates their parent.

| Wave | Scope | Verify | Rewrite | New | Retire | Authored pages | Key source files |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Wave 1 | Foundations: climate, surface runoff (incl. `uhyd` & run-on), ET | 66 | 17 | 3 | 4 | 86 | climate_control, cli_*, curno, sq_*, unit_hyd, rls_route*, ero_pkq, et_pot, et_act |
| Wave 2 | Soil water, aquifers, channel and water-body hydraulics | 17 | 35 | 5 | 19 | 57 | swr_*, aqu_1d_control, sd_channel_control3, ch_rtmusk, sd_rating_curve, sd_channel_sediment3, res_*, wetland_control |
| Wave 3 | Management, water allocation balance, conservation, urban, septic | 35 | 13 | 5 | 2 | 53 | actions, mgt_*, wallo_pou_deliv, wallo_return, smp_*, hru_urban*, sep_biozone |
| Wave 4 | Plant growth and erosion | 33 | 12 | 5 | 1 | 50 | pl_*, ero_*, stor_surfstor, swr_latsed |
| Wave 5 | Carbon, nutrients, pesticides, pathogens, land-phase transport | 81 | 33 | 2 | 8 | 116 | cbn_*, nut_*, pest_*, path_*, swr_subwq |
| Wave 6 | Gridded groundwater (`gwflow`), salinity, constituents | 0 | 0 | 15 | 0 | 15 | gwflow_*, salt_*, cs_*, se_reactions_* |

`references.md` (`Keep & Verify`) is updated in every wave and accounts for the remaining 1 page (total: 233 Verify, 110 Rewrite, 35 New, 34 Retire; 378 proposed pages).

### Order and gating

1. **Pre-Wave 1:** build `tools/check_theory_docs.py`, rename `section-1-climate/untitled/` → `chapter-1-1-energy/`, and update the 11 pilot pages (fixing `1-1.2.5-daily-net-radiation.md`) to `43ce5456`.
2. **Wave 1** first because every later page links to weather, runoff, and ET variables (linking spatial architecture to `io-docs/introduction/basin/spatial-objects.md`).
3. **Wave 2** keeps the water pathway together: soil water to aquifer to channel to water body.
4. **Wave 3** documents management, BMPs, and water allocation balance while cross-linking rule/priority setup in `io-docs/introduction-1/decision-tables/` and `water-allocation/`.
5. **Waves 4-5** follow carbon/residue coupling: plant growth and erosion supply the pools used by nutrient pages. Suspected bugs are logged in `MODEL_ISSUES.md` and noted on affected pages as bugs, not intended behavior.
6. **Wave 6** covers optional physics/chemistry modules (`2-4.3-gwflow/`, `salinity/`, `constituents/`).

## Automated checks

See "Validation checklist" in `THEORY_GAP_AUDIT.md`.
