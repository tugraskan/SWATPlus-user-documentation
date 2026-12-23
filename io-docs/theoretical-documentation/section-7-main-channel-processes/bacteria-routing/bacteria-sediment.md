# Bacteria Sediment

In legacy SWAT documentation (Neitsch et al., 2005; Bai and Lung, 2005; Pachepsky et al., 2006), stream bacteria exchange with streambed sediment is tied to sediment transport capacity ($conc_{\text{sed,ch,mx}}$ vs. initial sediment concentration $conc_{\text{sed,ch},i}$). When flow resuspends bed sediment ($conc_{\text{sed,ch},i} < conc_{\text{sed,ch,mx}}$):

$$sed_{\text{deg}} = \left(conc_{\text{sed,ch,mx}} - conc_{\text{sed,ch},i}\right)\,V_{\text{ch}}\,K_{\text{ch}}\,C_{\text{ch}} \qquad \text{7:5.2.1}$$

$$bact_{\text{deg}} = sed_{\text{deg}}\,conc_{\text{bact,sed}} \qquad \text{7:5.2.2}$$

$$\log\!\left(conc_{\text{bact,sed}}\right) = bsc_1\,\sin\!\left(bsc_2\,\frac{day - bsc_3}{366}\,\pi\right) + bsc_4 \qquad \text{7:5.2.3}$$

where $sed_{\text{deg}}$ is reentrained sediment ($\text{metric tons}$), $V_{\text{ch}}$ is reach water volume ($\text{m}^3$), $K_{\text{ch}}$ and $C_{\text{ch}}$ are channel erodibility and cover factors, $bact_{\text{deg}}$ is resuspended bacteria ($\text{\# cfu}$), $conc_{\text{bact,sed}}$ is streambed bacteria concentration ($\text{\# cfu/ton}$), $day$ is day of year, and $bsc_1$–$bsc_4$ are empirical sine coefficients.

When sediment deposits ($conc_{\text{sed,ch},i} > conc_{\text{sed,ch,mx}}$):

$$sed_{\text{dep}} = \left(conc_{\text{sed,ch},i} - conc_{\text{sed,ch,mx}}\right)\,V_{\text{ch}} \qquad \text{7:5.2.4}$$

$$bact_{\text{dep}} = bact_{\text{ch},i}\,\frac{K_p\,sed_{\text{dep}}}{V_{\text{ch}} + K_p\,\left(conc_{\text{sed,ch},i}\,V_{\text{ch}}\right)} \qquad \text{7:5.2.5}$$

$$K_p = 10^{-1.6}\,clay^{1.98} \qquad \text{7:5.2.6}$$

$$bact_{\text{ch}} = bact_{\text{ch},i} + bact_{\text{deg}} - bact_{\text{dep}} \qquad \text{7:5.2.7}$$

$$conc_{\text{bact,ch}} = \frac{bact_{\text{ch}}}{V_{\text{ch}}}\,10^{-4} \qquad \text{7:5.2.8}$$

where $sed_{\text{dep}}$ is deposited sediment ($\text{metric tons}$), $bact_{\text{dep}}$ is settled bacteria ($\text{\# cfu}$), $K_p$ is the bacteria sediment-water partition coefficient ($\text{m}^3/\text{ton}$), $clay$ is suspended clay percentage ($\%$), and $conc_{\text{bact,ch}}$ is stream bacteria concentration ($\text{\# cfu/100 mL}$).

In SWAT+, Equations 7:5.2.1–7:5.2.8 for streambed bacteria resuspension, seasonal sine concentration, clay-based $K_p$ partitioning, and settling are **not implemented**: channel pathogen routing simulates water-column die-off only.

### Source Code Implementation

**Classification: Not implemented (`ch_rtpath` declares no streambed sediment-bacteria partitioning, resuspension, or settling variables or calculations).**

Inspection of the variable declarations in [`ch_rtpath.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L63-L73) confirms that channel pathogen routing includes no `bsc` coefficients, $K_p$ partitioning, or `sed_deg`/`sed_dep` bacteria exchange terms (and leaves local reach indices uninitialized at `0`):

```fortran
      real, external :: Theta  !units         |description
      real :: path_tot = 0.    !10^4 cfu      |mass persistent bacteria
      real :: netwtr = 0.      !m^3 H2O       |net amount of water in reach during time step
      real :: tday = 0.        !day           |routing time for the reach
      real :: wtmp = 0.        !deg C         |temperature of water in reach
      real :: rchwtr = 0.      !m^3 H2O       |water stored in reach at beginning of day
      integer :: iwst = 0      !units         |description
      integer :: ipath = 0     !none          |pathogen counter
      integer :: jrch = 0      !none          |reach number
      integer :: iob = 0       !none          |
      integer :: icmd = 0      !none          |
```

For active channel sediment erosion and deposition routines (`sd_channel_sediment3`), see [Sediment Routing](../sediment-routing/README.md).

Table: SWAT+ status of streambed sediment-bacteria exchange terms.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Resuspension & seasonal bed $bact_{\text{deg}}$ (`7:5.2.1`–`7:5.2.3`) | None | Not implemented in `ch_rtpath` |
| Partitioning $K_p$ & settling `bact_dep` (`7:5.2.4`–`7:5.2.6`) | None | Not implemented in `ch_rtpath` |
| Channel pathogen storage | `ch_water(jrch)%path(ipath)` | Updated by die-off only in `ch_rtpath` |

### Related literature

- Neitsch et al. (2005), *SWAT Theoretical Documentation, Version 2005* (legacy sediment-bacteria equations 7:5.2.1–7:5.2.8).
- Bai and Lung (2005), *Modeling sediment impact on the transport of fecal bacteria* (partitioned settling, Equation 7:5.2.5).
- Pachepsky et al. (2006), *Transport and fate of manure-borne pathogens: Modeling perspective* (clay regression, Equation 7:5.2.6).

### Changes from SWAT 2009

SWAT+ removes streambed sediment-bacteria resuspension, seasonal sine concentration, clay-based $K_p$ partitioning, and settling from channel routing (`ch_rtpath` retains die-off only).
