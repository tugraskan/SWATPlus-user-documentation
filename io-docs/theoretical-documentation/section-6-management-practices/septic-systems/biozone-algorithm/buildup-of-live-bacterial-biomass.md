# Buildup of Live Bacterial Biomass

Microorganisms grow near the infiltrative surface of the soil absorption field by consuming organic material in septic tank effluent. Biochemical oxygen demand (BOD) represents this material in the biomass balance. Growth is estimated from the difference between the BOD carried into the biozone by effluent and the BOD carried out by percolation. Respiration, mortality, and sloughing reduce the live biomass pool.

The daily balance is written in mass per unit area.

$$
\Delta B = \alpha \frac{V_{\text{in}} C_{\text{in}} - V_{\text{perc}} C_{\text{out}}}{1000 A} - R_{\text{resp}} - R_{\text{mort}} - R_{\text{slough}} \qquad \text{6:4.1.1}
$$

where:

- $\Delta B$ is the net daily change in live biomass (kg/ha).
- $\alpha$ is the yield of live biomass per unit mass of BOD (kg/kg).
- $V_{\text{in}}$ is the daily effluent volume ($\text{m}^3$).
- $C_{\text{in}}$ is the effluent BOD concentration (mg/L).
- $V_{\text{perc}}$ is the daily percolation volume ($\text{m}^3$).
- $C_{\text{out}}$ is the biozone BOD concentration carried by percolation (mg/L).
- $A$ is the receiving area (ha).
- $R_{\text{resp}}$, $R_{\text{mort}}$, and $R_{\text{slough}}$ are the daily biomass losses to respiration, mortality, and sloughing (kg/ha).

The divisor 1000 converts the product of volume and concentration from grams to kilograms.

Respiration and mortality scale with the live biomass present when the daily balance is evaluated.

$$
R_{\text{resp}} = \gamma B \qquad \text{6:4.1.2}
$$

where:

- $R_{\text{resp}}$, $R_{\text{mort}}$, and $R_{\text{slough}}$ are the daily biomass losses to respiration, mortality, and sloughing (kg/ha).
- $\gamma$ is the respiration coefficient (dimensionless for the daily step).
- $B$ is live biomass before the daily update (kg/ha).

$$
R_{\text{mort}} = \phi B \qquad \text{6:4.1.3}
$$

where:

- $R_{\text{resp}}$, $R_{\text{mort}}$, and $R_{\text{slough}}$ are the daily biomass losses to respiration, mortality, and sloughing (kg/ha).
- $\phi$ is the mortality coefficient (dimensionless for the daily step).
- $B$ is live biomass before the daily update (kg/ha).

Flow through the pores can detach and export biomass. The loss follows an empirical power law of the percolation depth and is proportional to the biomass present.

$$
R_{\text{slough}} = \eta\,I_{\text{p}}^{\,\delta} B \qquad \text{6:4.1.4}
$$

where:

- $R_{\text{resp}}$, $R_{\text{mort}}$, and $R_{\text{slough}}$ are the daily biomass losses to respiration, mortality, and sloughing (kg/ha).
- $\eta$ is the fitted sloughing coefficient.
- $I_{\text{p}}$ is the daily percolation depth through the biozone (mm).
- $\delta$ is the sloughing exponent (dimensionless).
- $B$ is live biomass before the daily update (kg/ha).

![Figure 6:4-1. Vertical configuration of the effluent distribution chamber and soil absorption system](../../../../.gitbook/assets/new.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.1 Live biomass balance | $\Delta B = \alpha \frac{V_{\text{in}} C_{\text{in}} - V_{\text{perc}} C_{\text{out}}}{1000 A} - R_{\text{resp}} - R_{\text{mort}} - R_{\text{slough}}$ | **Modified**. Uses post-decay BOD for the export concentration and the HRU area for normalization. The inflow term is inactive in the current SWAT+ source because `qstemm` only receives zero assignments, a suspected bug. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L51-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L48) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |
| 6:4.1.2 Respiration | $R_{\text{resp}} = \gamma B$ | **Direct**. The corresponding daily coefficients multiply live biomass. The additional temperature multiplier in the code is fixed at one. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L114-L115) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L211) |
| 6:4.1.3 Mortality | $R_{\text{mort}} = \phi B$ | **Direct**. A daily coefficient multiplies live biomass. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L210-L211) |
| 6:4.1.4 Sloughing | $R_{\text{slough}} = \eta\,I_{\text{p}}^{\,\delta} B$ | **Direct**. Uses the percolation depth saved by the soil-water routine. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L213-L214) |
| Temperature multiplier of Jeong et al. (2011) | Not an equation | **Not implemented**. The temperature-dependent expression is commented out. The soil-temperature gate and soil-temperature adjustment operate separately. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L416-L419) [stmp_solt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138) |
| Daily biomass increment floor | Not an equation | **Code-only safeguard**. The floor of $10^{-6}$ kg/ha applies to the increment. It forces a gain on every active balance update, even when the unfloored balance predicts zero growth or net loss. The failing branch can reset the biomass state. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L156) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L123) converts inflow and percolation depths to daily volumes using HRU area. The active branch adds the incoming BOD load to the stored BOD pool and divides by the initial water volume to obtain a mixed concentration. It applies first-order decay to obtain `bode`, the concentration used in the percolation loss term. The source assigns `ctmp = 1.`, so the biomass yield, respiration, and mortality have no continuous temperature response. The HRU still gates the daily call at temperatures above 0 °C. In the soil temperature calculation, a layer at or below the biozone with temperature below 10 °C is adjusted toward 10 °C by retaining one tenth of the deficit, when operation is nonzero and the start year has been reached. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L114-L115) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L170) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L187-L189) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L246) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L416-L419) [stmp_solt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138)

The loss terms come from [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L214).

```fortran
    !! Respiration rate(kg/ha)  Eq. 4-2
    rrsp = ctmp * sep(isep)%rsp * biom(j)

    !! Mortality rate(kg/ha) Eq. 4-3
    rmort = ctmp * sep(isep)%mrt * biom(j)

    !! Slough-off rate(kg/ha)
    rslg = sep(isep)%slg1 * bz_perc(j) ** sep(isep)%slg2 * biom(j)
```

The daily biomass balance and state update are in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306).

```fortran
    !! daily change in live bacteria biomass(kg/ha) Eq. 4-1
    ! kg/ha = m^3 * mg/L/(1000.*ha)6
      rbiom(j) = ctmp*sep(isep)%bod_conv*(qin*                          &
           sepdb(sep(isep)%typ)%bodconcs -                              &
           qout * bode) / (1000. * bza) - (rrsp + rmort + rslg)
      rbiom(j) = max(1.e-06,rbiom(j))

    !! total live biomass in biozone(kg/ha)
    biom(j) = biom(j) + rbiom(j)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Effluent BOD concentration $C_{\text{in}}$ | `sepdb(sep(isep)%typ)%bodconcs` (with zero `qin` on input path) | Input ([bod](../../../../introduction-1/databases/septic.sep/bod.md), [typ](../../../../introduction-1/structural-practices/septic.str/typ.md)) |
| BOD yield and decay coefficients $\alpha$ | `bod_conv`, `bod_decay` | Input ([bod_conv](../../../../introduction-1/structural-practices/septic.str/bod_conv.md), [bod_decay](../../../../introduction-1/structural-practices/septic.str/bod_decay.md)) |
| Biomass respiration and mortality rates $\gamma$, $\phi$ | `rsp`, `mrt` | Input ([resp](../../../../introduction-1/structural-practices/septic.str/resp.md), [mort](../../../../introduction-1/structural-practices/septic.str/mort.md)) |
| Biomass sloughing parameters $\eta$, $\delta$ | `slg1`, `slg2` | Input ([slough1](../../../../introduction-1/structural-practices/septic.str/slough1.md), [slough2](../../../../introduction-1/structural-practices/septic.str/slough2.md)) |
| Percolation $I_{\text{p}}$ (mm), $V_{\text{perc}}$ ($\text{m}^3$) | `bz_perc(j)`, `qout` | Saved in `swr_percmicro` |
| Effluent volume $V_{\text{in}}$ ($\text{m}^3$) | `qin` | Stays at zero because `qstemm` is never assigned a nonzero value |
| Area $A$ (ha) | `bza` | HRU area |
| $C_{\text{out}}$ (mg/L) | `bode` | BOD concentration after decay |
| Live biomass $B$, change $\Delta B$ (kg/ha) | `biom(j)`, `rbiom(j)` | Updated at the end of `sep_biozone` |
| Losses $R_{\text{resp}}$, $R_{\text{mort}}$, $R_{\text{slough}}$ (kg/ha) | `rrsp`, `rmort`, `rslg` | Computed before the plaque balance |

### Changes from SWAT 2009

SWAT 2009 sums the effluent flow and concentration over the contributing systems. SWAT+ uses one effluent volume and concentration for the HRU. SWAT 2009 bases sloughing on pore velocity alone, while SWAT+ uses the percolation depth and multiplies the result by live biomass. SWAT+ also adds the increment floor. The temperature-dependent growth and loss adjustment described by Jeong et al. (2011) is inactive.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.1–6:4.1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Jeong, J., C. Santhi, J.G. Arnold, R. Srinivasan, S. Pradhan, and K. Flynn. 2011. Development of algorithms for modeling onsite wastewater systems within SWAT. _Transactions of the ASABE_ 54(5):1693–1704. [PDF](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf).
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
