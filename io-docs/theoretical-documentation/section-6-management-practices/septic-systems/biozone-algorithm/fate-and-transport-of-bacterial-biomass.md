# Fate and Transport of Bacterial Biomass

Respiration and mortality remove a fraction of the live biomass in the biozone each day. Mortality also supplies material for plaque, the residue that accumulates in the pore space. Water moving through the biozone can also detach material and carry it toward the soil below. The equations for respiration, mortality, and sloughing are given in [Buildup of Live Bacterial Biomass](buildup-of-live-bacterial-biomass.md).

Plaque gains mass from mortality and from solids in septic tank effluent. Sloughing removes plaque. The daily balance is:

$$
\Delta P = R_{\text{mort}} - R_{\text{slough}} + \frac{\sigma V_{\text{in}} C_{\text{TSS}}}{1000 A} \qquad \text{6:4.1.5}
$$

where:

- $\Delta P$ is the daily change in plaque (kg/ha).
- $R_{\text{mort}}$ and $R_{\text{slough}}$ are the daily mortality gain and sloughing loss (kg/ha).
- $\sigma$ is the fraction of incoming solids that contributes to plaque (dimensionless).
- $V_{\text{in}}$ is the daily effluent volume ($\text{m}^3$).
- $C_{\text{TSS}}$ is the total suspended solids concentration of the effluent (mg/L).
- $A$ is the receiving area (ha).

The divisor 1000 converts the product of volume and concentration from grams to kilograms. Stored plaque does not decrease through this balance. When sloughing exceeds the gains, the daily change is zero.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.5 Plaque balance | $\Delta P = R_{\text{mort}} - R_{\text{slough}} + \frac{\sigma V_{\text{in}} C_{\text{TSS}}}{1000 A}$ | **Modified**. Uses HRU area, one effluent record's suspended solids, and the modified sloughing term. The zero inflow makes the solids term inactive. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L109) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L120-L123) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224) |
| Nonnegative daily plaque increment | Not an equation | **Code-only safeguard**. Floors the increment at zero before adding it to stored plaque. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L219-L224) |
| Continuous temperature correction described by Jeong et al. (2011) | Not an equation | **Not implemented**. The temperature expression is commented out. The separate above-freezing call gate is active. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) |

The active balance uses the live biomass pool `biom` and the plaque pool `plqm`. The temperature multiplier `ctmp` is fixed at one. Sloughing uses the percolation depth saved by the active biozone routing branch. Routing records `bz_perc` before subsequent flow adjustments, and successive passes through the layer overwrite that value. The biology routine runs after water routing, once the operating year has been reached and the biozone is above freezing. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L117) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L92) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L126-L133) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)

On days when routing skips the active biozone calculation, the last stored percolation depth can carry over into the sloughing and outflow terms. This is a suspected bug in the current SWAT+ source. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L45-L48) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L103-L118) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L120-L123) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L213-L214)

The same sloughing term enters the plaque balance and the live biomass balance. The active update floors the net plaque change at zero, so sloughing can offset new accumulation but cannot deplete stored plaque through this balance. The reactivation branch resets the plaque pool to zero. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L159) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306)

For the respiration, mortality, and sloughing terms (`rrsp`, `rmort`, `rslg` at lines 207–214), see [Buildup of Live Bacterial Biomass](buildup-of-live-bacterial-biomass.md). Plaque accumulation comes from [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224):

```fortran
    !! Build up of plqm(kg/ha) Eq.4-5
    ! kg/ha (perday) = kg/ha + dimensionless * m^3/d * mg/l / (1000*ha)
      rplqm = (rmort - rslg) + sep(isep)%plq * qin *                    &
                       sepdb(sep(isep)%typ)%tssconcs / (1000. * bza)
    rplqm = max(0.,rplqm)

    !! Add build up to plqm  ! kg/ha = kg/ha + kg/ha
      plqm(j) = plqm(j) + rplqm
```

The effluent solids term uses the selected database record's total suspended solids concentration and the HRU area. The inflow volume comes from `qstemm`. A source search found only zero initialization and reset assignments for `qstemm`, leaving the effluent solids term at zero in the current SWAT+ source. This is a suspected bug in the current SWAT+ source. [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L9) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L109) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L43-L51)

The system coefficients and effluent concentrations are read into separate records. [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) [septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L49)

Inputs and state used on this page:

- Operation flag and start year: `opt`, `yr`. Input: [operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Plaque conversion and suspended solids $\sigma$ | `plq`, `tssconcs` (from `typ`) | Input ([tds_conv](../../../../introduction-1/structural-practices/septic.str/tds_conv.md), [tss](../../../../introduction-1/databases/septic.sep/tss.md), [typ](../../../../introduction-1/structural-practices/septic.str/typ.md)) |
| Change in plaque $\Delta P$ (kg/ha) | `rplqm` | Added to `plqm(j)` after the zero floor |
| $R_{\text{mort}}$, $R_{\text{slough}}$ (kg/ha) | `rmort`, `rslg` | See [Buildup of Live Bacterial Biomass](buildup-of-live-bacterial-biomass.md) |
| $V_{\text{in}}$ ($\text{m}^3$) | `qin` | Stays at zero because `qstemm` is never assigned a nonzero value |
| $C_{\text{TSS}}$ (mg/L) | `sepdb(sep(isep)%typ)%tssconcs` | [tss](../../../../introduction-1/databases/septic.sep/tss.md) in `septic.sep` |
| $A$ (ha) | `bza` | HRU area |

### Changes from SWAT 2009

SWAT 2009 sums the solids load over the contributing systems and uses total solids and the drainfield area. SWAT+ uses one effluent volume, suspended solids, and the HRU area. SWAT 2009 permits a net plaque loss when sloughing exceeds the gains, while SWAT+ floors the daily change at zero.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.2–6:4.1.3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
- Jeong, J., C. Santhi, J.G. Arnold, R. Srinivasan, S. Pradhan, and K. Flynn. 2011. Development of algorithms for modeling onsite wastewater systems within SWAT. _Transactions of the ASABE_ 54(5):1693–1704. [PDF](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf).
