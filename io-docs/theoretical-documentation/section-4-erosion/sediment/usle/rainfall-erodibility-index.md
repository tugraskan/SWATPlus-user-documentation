# Rainfall Erodibility Index

The rainfall erosion index $EI_{USLE}$ for a rainstorm is the product of total storm kinetic energy and the maximum 30-minute rainfall intensity (Wischmeier and Smith, 1978):

$$EI_{USLE} = E_{storm}\,I_{30} \qquad \text{4:1.2.2}$$

where $EI_{USLE}$ is the rainfall erosion index ($0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$), $E_{storm}$ is total storm kinetic energy ($0.0017\text{ m metric ton/m}^{2}$), and $I_{30}$ is the maximum 30-minute intensity (mm/hr).

Storm energy depends on rainfall amount and intensity distribution through the event. With daily rainfall totals, rainfall intensity is assumed to decay exponentially during the storm:

$$i_t = i_{mx}\exp\!\left(-\frac{t}{k_i}\right) \qquad \text{4:1.2.3}$$

where $i_t$ is rainfall intensity at time $t$ (mm/hr), $i_{mx}$ is the maximum rainfall intensity (mm/hr), $t$ is time (hr), and $k_i$ is the exponential intensity decay constant (hr).

The USLE unit energy equation is:

$$E_{storm} = \Delta R_{day}\left(12.1 + 8.9\log_{10}\!\left[\frac{\Delta R_{day}}{\Delta t}\right]\right) \qquad \text{4:1.2.4}$$

where $\Delta R_{day}$ is rainfall during interval $\Delta t$ ($\text{mm H}_{2}\text{O}$) and $\Delta t$ is time interval length (hr). In integral form:

$$E_{storm} = 12.1\int_0^{\infty} i_t\,dt + 8.9\int_0^{\infty} i_t\log_{10}i_t\,dt \qquad \text{4:1.2.5}$$

Combining Equations 4:1.2.3 and 4:1.2.5 and integrating yields daily storm kinetic energy (in $\text{m metric ton/ha}$, or scaled by $1/1000$ to express $EI_{USLE}$ in $0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$):

$$E_{storm} = \frac{R_{day}}{1000}\left(12.1 + 8.9\left(\log_{10}[i_{mx}] - 0.4343\right)\right) \qquad \text{4:1.2.6}$$

where $R_{day}$ is daily precipitation ($\text{mm H}_{2}\text{O}$) and $i_{mx}$ is maximum rainfall intensity (mm/hr). Integrating Equation 4:1.2.3 gives total precipitation and cumulative depth at time $t$:

$$R_{day} = i_{mx}\,k_i \qquad \text{4:1.2.7}$$

$$R_t = R_{day}\left(1 - \exp\!\left[-\frac{t}{k_i}\right]\right) \qquad \text{4:1.2.8}$$

where $R_t$ is rainfall falling during duration $t$ ($\text{mm H}_{2}\text{O}$). Given the maximum half-hour rainfall fraction $\alpha_{0.5}$ (see [Maximum Half-Hour Rainfall](../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md) and [Chapter 1:3](../../../section-1-climate/chapter-1-3-weather-generator/1-3.2-maximum-half-hour-rainfall/README.md)):

$$R_{0.5} = \alpha_{0.5}\,R_{day} \qquad \text{4:1.2.9}$$

where $R_{0.5}$ is maximum half-hour rainfall ($\text{mm H}_{2}\text{O}$) and $\alpha_{0.5}$ is the maximum half-hour rainfall fraction (dimensionless). Substituting Equations 4:1.2.7 and 4:1.2.9 into Equation 4:1.2.8 at $t = 0.5\text{ hr}$ yields maximum rainfall intensity and maximum 30-minute intensity:

$$i_{mx} = -2\,R_{day}\ln\!\left(1 - \alpha_{0.5}\right) \qquad \text{4:1.2.10}$$

$$I_{30} = 2\,\alpha_{0.5}\,R_{day} \qquad \text{4:1.2.11}$$

where $I_{30}$ is maximum 30-minute rainfall intensity (mm/hr).

### Source Code Implementation

**Classification: Direct implementation.** SWAT+ evaluates Equations 4:1.2.10, 4:1.2.11, 4:1.2.6, and 4:1.2.2 in sequence inside `ero_eiusle` whenever `w%precip > 1.e-4` (and `qday > 1.e-6`, `qp_cms > 1.e-6`), flooring `usle_ei` below `1.e-4` to zero.

The rainfall erodibility calculation is implemented in [`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L60):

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

Table 4:1-6: SWAT+ input variables that pertain to USLE rainfall erodibility and sediment yield.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $EI_{USLE}$ | `usle_eifac(j)` (`usle_ei`) | Calculated daily in `ero_eiusle` |
| $R_{day}$ ($\text{mm H}_{2}\text{O}$) | `w%precip` | Daily HRU weather station precipitation |
| $\alpha_{0.5}$ | `wst(iwst)%weat%precip_half_hr` | Daily half-hour rainfall fraction; see [Chapter 1:2](../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md) |
| $i_{mx}$ (mm/hr), $I_{30}$ (mm/hr) | `pkrf`, `pkrf30` | Intermediate variables in `ero_eiusle` |
| $K_{USLE}$, $rock$, $P_{USLE}$, $L_{hill}$, $slp$ | `soil(j)%ly(1)%usle_k`, `soil(j)%phys(1)%rock`, `hru(j)%lumv%usle_p`, `hru(j)%topo%slope_len`, `hru(j)%topo%slope` | See [Coarse Fragment Factor](../musle/coarse-fragment-factor.md) |

### Related literature

Wischmeier and Smith (1978) derived the $EI_{USLE}$ storm energy-intensity product, and Williams (1995) documented the daily exponential storm-intensity integration used in SWAT/EPIC.

### Changes from SWAT 2009

Equations 4:1.2.2 to 4:1.2.11 are unchanged (fixing the `1n` typographical error in legacy Equation 4:1.2.10 to $\ln$). Table 4:1-6 replaces legacy `.sol`, `crop.dat`, `.mgt`, and `.hru` input names with current SWAT+ weather and landscape structures (`soils.sol`, `plants.plt`, `cons_practice.lum`, `topography.hyd`).
