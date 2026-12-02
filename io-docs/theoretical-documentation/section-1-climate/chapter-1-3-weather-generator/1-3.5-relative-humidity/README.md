# 1:3.5 Relative Humidity

Relative humidity is required by SWAT+ when the Penman–Monteith or Priestley–Taylor equation is used to estimate potential evapotranspiration, and is also used to compute vapor pressure deficit in plant growth and atmospheric radiation in stream temperature modeling. Daily average relative humidity values are generated from a triangular distribution using monthly mean relative humidity (Williams, for EPIC; Sharpley and Williams, 1990), as detailed in [1:3.5.1 Mean Monthly Relative Humidity](1-3.5.1-mean-monthly-relative-humidity.md), [1:3.5.2 Generated Daily Value](1-3.5.2-generated-daily-value.md), and [1:3.5.3 Adjustment for Clear/Overcast Conditions](1-3.5.3-adjustment-for-clear-overcast-conditions.md). See **Source Code Implementation** below for SWAT+ initialization and routine details.

## Source Code Implementation

In [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L212-L219) and [`cli_rhgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_rhgen.f90#L51-L67), the weather generator accepts either monthly average dew-point temperatures or direct monthly relative humidity fractions (`0 <= dew_ave <= 1` sets `idewpt = 1`), adjusts for wet/dry day occurrence, and draws the daily value from a triangular distribution.

### Related literature

* **Inherited from SWAT 2009:** Sharpley and Williams (1990), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) for the EPIC/WXGEN triangular relative humidity generator.
