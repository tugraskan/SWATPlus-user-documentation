# Rainfall Erodibility Index

The rainfall erosion index $EI_{USLE}$ for a rainstorm is the product of total storm kinetic energy and the maximum 30-minute rainfall intensity (Wischmeier and Smith, 1978):

$$EI_{USLE} = E_{storm}\,I_{30} \qquad \text{4:1.2.2}$$

where:
* $EI_{USLE}$ is the rainfall erosion index ($0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$),
* $E_{storm}$ is total storm kinetic energy ($0.0017\text{ m metric ton/m}^{2}$),
* $I_{30}$ is the maximum 30-minute intensity (mm/hr).

Storm energy depends on rainfall amount and intensity distribution through the event. With daily rainfall totals, rainfall intensity is assumed to decay exponentially during the storm:

$$i_t = i_{mx}\exp\!\left(-\frac{t}{k_i}\right) \qquad \text{4:1.2.3}$$

where:
* $i_t$ is rainfall intensity at time $t$ (mm/hr),
* $i_{mx}$ is the maximum rainfall intensity (mm/hr),
* $t$ is time (hr),
* $k_i$ is the exponential intensity decay constant (hr).

The USLE unit energy equation is:

$$E_{storm} = \Delta R_{day}\left(12.1 + 8.9\log_{10}\!\left[\frac{\Delta R_{day}}{\Delta t}\right]\right) \qquad \text{4:1.2.4}$$

where:
* $E_{storm}$ is storm kinetic energy during interval $\Delta t$ ($\text{m metric ton/m}^{2}$, unit-scaled),
* $\Delta R_{day}$ is rainfall during interval $\Delta t$ ($\text{mm H}_{2}\text{O}$),
* $\Delta t$ is time interval length (hr).

In integral form:

$$E_{storm} = 12.1\int_0^{\infty} i_t\,dt + 8.9\int_0^{\infty} i_t\log_{10}i_t\,dt \qquad \text{4:1.2.5}$$

where:
* $E_{storm}$ is total storm kinetic energy ($\text{m metric ton/m}^{2}$, unit-scaled),
* $i_t$ is rainfall intensity at time $t$ (mm/hr),
* $t$ is time (hr).

Combining Equations 4:1.2.3 and 4:1.2.5 and integrating yields daily storm kinetic energy (in $\text{m metric ton/ha}$, or scaled by $1/1000$ to express $EI_{USLE}$ in $0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$):

$$E_{storm} = \frac{R_{day}}{1000}\left(12.1 + 8.9\left(\log_{10}[i_{mx}] - 0.4343\right)\right) \qquad \text{4:1.2.6}$$

where:
* $E_{storm}$ is daily storm kinetic energy ($0.0017\text{ m metric ton/m}^{2}$),
* $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$),
* $i_{mx}$ is maximum rainfall intensity (mm/hr).

Integrating Equation 4:1.2.3 gives total precipitation and cumulative depth at time $t$:

$$R_{day} = i_{mx}\,k_i \qquad \text{4:1.2.7}$$

where:
* $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$),
* $i_{mx}$ is maximum rainfall intensity (mm/hr),
* $k_i$ is the exponential intensity decay constant (hr).

$$R_t = R_{day}\left(1 - \exp\!\left[-\frac{t}{k_i}\right]\right) \qquad \text{4:1.2.8}$$

where:
* $R_t$ is rainfall falling during duration $t$ ($\text{mm H}_{2}\text{O}$),
* $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$),
* $t$ is time (hr),
* $k_i$ is the exponential intensity decay constant (hr).

Given the maximum half-hour rainfall fraction $\alpha_{0.5}$ (see [Maximum Half-Hour Rainfall](../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md) and [Chapter 1:3](../../../section-1-climate/chapter-1-3-weather-generator/1-3.2-maximum-half-hour-rainfall/README.md)):

$$R_{0.5} = \alpha_{0.5}\,R_{day} \qquad \text{4:1.2.9}$$

where:
* $R_{0.5}$ is maximum half-hour rainfall ($\text{mm H}_{2}\text{O}$),
* $\alpha_{0.5}$ is the maximum half-hour rainfall fraction (dimensionless),
* $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$).

Substituting Equations 4:1.2.7 and 4:1.2.9 into Equation 4:1.2.8 at $t = 0.5\text{ hr}$ yields maximum rainfall intensity and maximum 30-minute intensity:

$$i_{mx} = -2\,R_{day}\ln\!\left(1 - \alpha_{0.5}\right) \qquad \text{4:1.2.10}$$

where:
* $i_{mx}$ is maximum rainfall intensity (mm/hr),
* $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$),
* $\alpha_{0.5}$ is the maximum half-hour rainfall fraction (dimensionless).

$$I_{30} = 2\,\alpha_{0.5}\,R_{day} \qquad \text{4:1.2.11}$$

where:
* $I_{30}$ is maximum 30-minute rainfall intensity (mm/hr),
* $\alpha_{0.5}$ is the maximum half-hour rainfall fraction (dimensionless),
* $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Rainfall erodibility index | 4:1.2.2, 4:1.2.6, 4:1.2.10, 4:1.2.11 | Direct. Evaluates `pkrf` (`i_{mx}`), `pkrf30` (`I_{30}`), and combined `usle_ei` in `ero_eiusle` whenever `w%precip > 1.e-4` (and `qday > 1.e-6`, `qp_cms > 1.e-6`), flooring values below `1.e-4` to zero. |
| Exponential storm-intensity derivation | 4:1.2.3–4:1.2.5, 4:1.2.7–4:1.2.9 | Analytical derivation steps underlying Equations 4:1.2.6, 4:1.2.10, and 4:1.2.11; not evaluated individually at runtime. |

The rainfall erodibility calculation is implemented in [`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L60):

[`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L60)

```fortran
      if (w%precip > 1.e-4) then
        xb = -2. * Log(1. - wst(iwst)%weat%precip_half_hr)
        pkrf30 = 2. * w%precip * wst(iwst)%weat%precip_half_hr
        pkrf = xb * w%precip
        usle_ei = w%precip * (12.1 + 8.9 * (Log10(pkrf) - .4343)) * pkrf30 / 1000.
        if (usle_ei < 1.e-4) usle_ei = 0.
        usle_eifac(j) = usle_ei
      endif
```

Notice that `ero_eiusle` uses raw daily weather precipitation `w%precip` directly without separating rain from snowfall (so a winter day with snow precipitation and positive snowmelt runoff still triggers `w%precip` in Equation 4:1.2.10). Also note that on days where `w%precip <= 1.e-4`, `usle_ei` is not explicitly zeroed before return in `ero_eiusle` (though `surface` only calls `ero_eiusle` on runoff events).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $EI_{USLE}$ | `usle_eifac(j)` (`usle_ei`) | Calculated daily in `ero_eiusle` |
| $E_{storm}$ | `w%precip * (12.1 + 8.9 * (Log10(pkrf) - .4343)) / 1000.` | Combined inline into `usle_ei` in `ero_eiusle` |
| $I_{30}$ (mm/hr) | `pkrf30` | Intermediate variable in `ero_eiusle` |
| $i_{mx}$ (mm/hr) | `pkrf` | Intermediate variable in `ero_eiusle` |
| $R_{day}$ ($\text{mm H}_{2}\text{O}$) | `w%precip` | Daily HRU weather station precipitation |
| $\alpha_{0.5}$ | `wst(iwst)%weat%precip_half_hr` | Daily half-hour rainfall fraction; see [Chapter 1:2](../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md) |
| $i_t$, $t$, $k_i$, $\Delta R_{day}$, $\Delta t$, $R_t$, $R_{0.5}$ | Analytical derivation terms | Eliminated analytically to yield Equations 4:1.2.6, 4:1.2.10, and 4:1.2.11 |

### Changes from SWAT 2009

Equations 4:1.2.2 to 4:1.2.11 are unchanged (fixing the `1n` typographical error in legacy Equation 4:1.2.10 to $\ln$). Table 4:1-6 replaces legacy `.sol`, `crop.dat`, `.mgt`, and `.hru` input names with current SWAT+ weather and landscape structures (`soils.sol`, `plants.plt`, `cons_practice.lum`, `topography.hyd`).

Table 4:1-6: SWAT+ input variables that pertain to USLE rainfall erodibility and sediment yield.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `PCP`, `R0.5` | `w%precip`, `wst(iwst)%weat%precip_half_hr` | Daily HRU precipitation and half-hour rainfall fraction |
| `USLE_K` | `soil(j)%ly(1)%usle_k` | [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` |
| `ROCK` | `soil(j)%phys(1)%rock` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |
| `USLE_P` | `hru(j)%lumv%usle_p` | [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` |
| `SLSUBBSN`, `HRU_SLP` | `hru(j)%topo%slope_len`, `hru(j)%topo%slope` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md), [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.2, Eqs. 4:1.2.2–4:1.2.11. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
