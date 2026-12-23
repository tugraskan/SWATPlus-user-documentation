# 2:1.3 Peak Runoff Rate

The peak runoff rate is the maximum runoff flow rate that occurs with a given rainfall event. The peak runoff rate is an indicator of the erosive power of a storm and is used to predict sediment loss.

Historically, SWAT adapted the rational method, which assumes that if rainfall of intensity $i$ begins at time $t = 0$ and continues indefinitely, the runoff rate increases until the time of concentration, $t = t_{\text{conc}}$, when the entire contributing area is draining to the outlet:

$$q_{\text{peak}} = \frac{C\,i\,\text{Area}}{3.6} \qquad \text{2:1.3.1}$$

where:
- $q_{\text{peak}}$ is the peak runoff rate (m3/s)
- $C$ is the runoff coefficient (dimensionless)
- $i$ is the rainfall intensity (mm/hr)
- $\text{Area}$ is the contributing drainage area (km2)
- $3.6$ is a unit conversion factor

In SWAT+, peak runoff rate is calculated per HRU rather than at the legacy subbasin scale, estimating each HRU's tributary channel length directly from HRU area. The active procedures in this subsection are:

* **[2:1.3.1 Time of Concentration](2-1.3.1-time-of-concentration/README.md):** Overland and tributary-channel travel times summed to $t_{\text{conc}}$.
* **[2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md):** Two methods for estimating peak runoff rate from daily HRU surface runoff depth $Q_{\text{day}}$ and $t_{\text{conc}}$:
  1. **NRCS dimensionless unit hydrograph (default):** Computes peak runoff directly from HRU area, $Q_{\text{day}}$, $t_{\text{conc}}$, and a peak rate factor. The same NRCS expression is also used when ponded wetlands flush.
  2. **Half-hour rainfall intensity / modified rational method:** Uses the fraction of daily rainfall occurring within the time of concentration ($\alpha_{tc}$, equation 2:S1.9) in the modified rational formula (equation 2:1.3.15).

See **Source Code Implementation** below for active subroutines, code switches, input mappings, and parameter defaults.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Rational peak runoff formula | 2:1.3.1 | Conceptual origin only; SWAT+ does not evaluate the general rational formula directly, dispatching instead to [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) (see [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md)). |

Whenever `qday > 1.e-6` mm, [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L64-L67) dispatches to [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) before HRU surface runoff lag ([`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) runs later in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L635)), so `qday` equals unlagged `surfq(j)` when peak runoff is computed:

[`surface.f90#L64-L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L64-L67)

```fortran
      if (qday > 1.e-6) then
        !! compute peak rate - qp_cms in m3/s
        call ero_pkq
      end if
```

Rather than scaling a subbasin channel length by `HRU_FR`, [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L56-L68) estimates each HRU's tributary channel length directly from HRU area. The peak rate method is selected by [sed\_det](../../../../introduction-1/basin-1/codes.bsn/sed_det.md) (`bsn_cc%sed_det`) in `codes.bsn`: `sed_det = 0` (default) applies the NRCS dimensionless unit hydrograph with `prf` ([adj\_pkrt\_sed](../../../../introduction-1/basin-1/parameters.bsn/adj_pkrt_sed.md) in `parameters.bsn`), which is also used when ponded wetlands flush in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L230) regardless of `sed_det`; `sed_det = 1` applies the half-hour rainfall intensity / modified rational method. See [2:1.3.1 Time of Concentration](2-1.3.1-time-of-concentration/README.md) and [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md) for the active equations and code excerpts.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $q_{\text{peak}}$ | `qp_cms` | Computed in [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) (see [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md)) |
| $C$, $i$ | Not computed separately | Under `sed_det = 1`, `C * R_day` cancels analytically to `qday`, and `altc * qday / tconc(j)` replaces `C * i` in [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L48) |
| $\text{Area}$ | `hru(j)%km` (and `hru(j)%area_ha`) | [area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` (`hru%km = area_ha / 100`) |

### Changes from SWAT 2009

SWAT+ moves peak runoff estimation from the subbasin scale to individual HRUs and retires SWAT 2009's standalone **Runoff Coefficient** ($C = Q_{\text{surf}} / R_{\text{day}}$, historical Eq. `2:1.3.15`) and **Rainfall Intensity** ($i = R_{tc} / t_{\text{conc}}$, $R_{tc} = \alpha_{tc}\,R_{\text{day}}$, $\alpha_{tc,\min} = t_{\text{conc}} / 24$, historical Eqs. `2:1.3.16`–`2:1.3.19`). The default option (`sed_det = 0`) uses the NRCS peak rate factor instead of the rational formula. Under `sed_det = 1`, `C * R_day` cancels analytically to $Q_{\text{day}}$, so [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L48) evaluates $\alpha_{tc}$ directly from the half-hour rainfall fraction (`2:S1.9`) without enforcing $\alpha_{tc} \ge t_{\text{conc}}/24$.

### Related literature

* Hershfield, D. M. (1961). *Rainfall Frequency Atlas of the United States for Durations from 30 Minutes to 24 Hours and Return Periods from 1 to 100 Years*. U.S. Weather Bureau Technical Paper No. 40.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:1.3, Eq. 2:1.3.1 and §§2:1.3.2–2:1.3.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Soil Conservation Service (SCS). (1972). *National Engineering Handbook*, Section 4: Hydrology, Chapters 4–10. U.S. Department of Agriculture.
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology*, pp. 909–1000. Water Resources Publications, Highlands Ranch, CO.
