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
  2. **Half-hour rainfall intensity / modified rational method:** Uses the fraction of daily rainfall occurring within the time of concentration ($\alpha_{tc}$, equation 2:S1.9) in the modified rational formula (2:1.3.20).

See **Source Code Implementation** below for active subroutines, code switches, input mappings, and parameter defaults.

### Source Code Implementation

| Equation | Relationship to current SWAT+ code |
| --- | --- |
| 2:1.3.1 | Conceptual origin only; SWAT+ does not evaluate the general rational formula directly, dispatching instead to [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) (see [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md)). |
| 2:1.3.15–2:1.3.18 | Not computed separately; under `sed_det = 1`, `C * R_day` cancels analytically to `qday` (`surfq(j)`), and `altc` is evaluated without enforcing `tconc(j) / 24`. |

Whenever `qday > 1.e-6` mm, [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L64-L67) dispatches to [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) before HRU surface runoff lag ([`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) runs later in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L635)), so `qday` equals unlagged `surfq(j)` when peak runoff is computed:

[`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L64-L67)

```fortran
      if (qday > 1.e-6) then
        !! compute peak rate - qp_cms in m3/s
        call ero_pkq
      end if
```

Rather than scaling a subbasin channel length by `HRU_FR`, [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L56-L68) estimates each HRU's tributary channel length directly from HRU area. The peak rate method is selected by [sed\_det](../../../../introduction-1/basin-1/codes.bsn/sed_det.md) in `codes.bsn`: `sed_det = 0` (default) applies the NRCS dimensionless unit hydrograph with `prf` ([adj\_pkrt\_sed](../../../../introduction-1/basin-1/parameters.bsn/adj_pkrt_sed.md) in `parameters.bsn`), which is also used when ponded wetlands flush in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L230) regardless of `sed_det`; `sed_det = 1` applies the half-hour rainfall intensity / modified rational method. See [2:1.3.1 Time of Concentration](2-1.3.1-time-of-concentration/README.md) and [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md) for the active equations and code excerpts.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Peak runoff rate ($q_{\text{peak}}$) | `qp_cms` | Computed in [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L42-L54) (see [2:1.3.4 Peak Rate Options](2-1.3.4-peak-rate-options.md)) |
| Peak rate method switch (`0` NRCS UH, `1` rational) | `bsn_cc%sed_det` | [sed\_det](../../../../introduction-1/basin-1/codes.bsn/sed_det.md) in `codes.bsn` |
| Contributing drainage area ($\text{Area}$) | `hru(j)%km` (and `hru(j)%area_ha`) | [area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` (`hru%km = area_ha / 100`) |
| Unit conversion factor ($3.6$) | `3.6` | Built-in constant in [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L48) |
| HRU time of concentration ($t_{\text{conc}}$) | `tconc(j)` | Calculated in [`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L56-L68) ([2:1.3.1](2-1.3.1-time-of-concentration/README.md)) |
| Daily HRU surface runoff before lag ($Q_{\text{day}}$, $Q_{\text{surf}}$) | `qday` (`surfq(j)`) | Calculated in [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L62) |
| Runoff coefficient ($C$), daily rainfall ($R_{\text{day}}$), rainfall intensity ($i$), storm rainfall ($R_{tc}$) | Not computed separately | Under `sed_det = 1`, `C * R_day` cancels analytically to `qday` and `altc * qday / tconc(j)` replaces `C * i` in [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L48) |
| Rainfall fraction during $t_{\text{conc}}$ ($\alpha_{tc}$) | `altc` | Computed in [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L46) without enforcing $\alpha_{tc,\min} = t_{\text{conc}}/24$ |

### Earlier SWAT method

Earlier SWAT documentation included standalone sections for **Runoff Coefficient** (`2:1.3.15`) and **Rainfall Intensity** (`2:1.3.16`–`2:1.3.19`):

$$C = \frac{Q_{\text{surf}}}{R_{\text{day}}} \qquad \text{2:1.3.15}$$

$$i = \frac{R_{tc}}{t_{\text{conc}}}, \qquad R_{tc} = \alpha_{tc}\,R_{\text{day}}, \qquad \alpha_{tc,\min} = \frac{t_{\text{conc}}}{24} \qquad \text{2:1.3.16–2:1.3.18}$$

where:
- $C$ is the runoff coefficient (dimensionless)
- $Q_{\text{surf}}$ is surface runoff (mm H2O)
- $R_{\text{day}}$ is daily rainfall (mm H2O)
- $i$ is rainfall intensity (mm/hr)
- $R_{tc}$ is rainfall during $t_{\text{conc}}$ (mm H2O)
- $\alpha_{tc}$ is the fraction of daily rain during $t_{\text{conc}}$
- $\alpha_{tc,\min}$ is the theoretical lower bound on $\alpha_{tc}$
- $t_{\text{conc}}$ is the time of concentration (hr)

Those standalone quantities are **not computed separately in this version of SWAT+**. The default option (`sed_det = 0`) does not use the rational formula at all. Under `sed_det = 1`, `C * R_day` cancels analytically to $Q_{\text{day}}$, so [`ero_pkq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_pkq.f90#L45-L48) evaluates $\alpha_{tc}$ directly from the half-hour rainfall fraction (`2:S1.9`) without enforcing the theoretical lower bound $\alpha_{tc} \ge t_{\text{conc}}/24$ (`2:1.3.18`).

### Related literature

- **Inherited from SWAT 2009:** Williams (1995), Hershfield (1961), Soil Conservation Service (SCS, 1972), and the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) describe the rational formula origin and the historical runoff-coefficient and rainfall-intensity derivations.
