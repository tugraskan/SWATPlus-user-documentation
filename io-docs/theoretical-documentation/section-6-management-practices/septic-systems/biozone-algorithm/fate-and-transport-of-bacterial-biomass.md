# Fate and Transport of Bacterial Biomass

Respiration and mortality remove a fraction of the live biomass in the biozone each day. Mortality also supplies material for plaque, the residue that accumulates in the pore space.

$$
R_{\text{resp}} = \gamma B \qquad \text{(2)}
$$

where $R_{\text{resp}}$ is the daily respiration loss (kg/ha), $\gamma$ is the dimensionless respiration coefficient for a daily step, and $B$ is live biomass before the daily update (kg/ha).

$$
R_{\text{mort}} = \phi B \qquad \text{(3)}
$$

where $R_{\text{mort}}$ is the daily mortality loss (kg/ha), $\phi$ is the dimensionless mortality coefficient for a daily step, and $B$ is live biomass before the daily update (kg/ha).

Water moving through the biozone can detach material and carry it toward the soil below. The historical model estimates this sloughing loss as a power of pore velocity.

$$
R_{\text{slough}} = \eta v_{\text{p}}^{\delta} \qquad \text{(4)}
$$

where $R_{\text{slough}}$ is the daily sloughing loss (kg/ha), $\eta$ is the fitted coefficient in kg/ha per (mm/day) raised to $\delta$, $v_{\text{p}}$ is biozone pore velocity (mm/day), and $\delta$ is the dimensionless exponent.

Plaque gains mass from mortality and from solids in septic tank effluent. Sloughing removes plaque. Written as a balance over one day, the historical equation is

$$
\Delta P = R_{\text{mort}}
+ \frac{\sigma \sum_i V_{\text{eff},i} C_{\text{solids},i}}{1000 A_{\text{d}}}
- R_{\text{slough}}
\qquad \text{(5)}
$$

where:

- $\Delta P$ is the daily change in plaque (kg/ha).
- $R_{\text{mort}}$ and $R_{\text{slough}}$ are the daily mortality gain and sloughing loss, respectively (kg/ha).
- $\sigma$ is the dimensionless fraction of incoming solids contributing to plaque.
- $i$ indexes the septic systems contributing effluent during the day.
- $V_{\text{eff},i}$ is the daily effluent volume from system $i$ (m³).
- $C_{\text{solids},i}$ is its total solids concentration (mg/L).
- $A_{\text{d}}$ is the drainfield area (ha). The factor of 1000 converts the volume–concentration product from grams to kilograms.

### Source Code Implementation

The active balance uses the live biomass pool `biom` and the plaque pool `plqm`. The temperature multiplier `ctmp` is fixed at one. Sloughing uses the percolation depth saved by the active biozone routing branch. Routing records `bz_perc` before subsequent flow adjustments, and successive passes through the layer overwrite that value. The biology routine runs after water routing, once the operating year has been reached and the biozone is above freezing. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L117) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L92) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L126-L133) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)

On days when routing skips the active biozone calculation, the last stored percolation depth can carry over into the sloughing and outflow terms. This is a suspected bug in 43ce5456. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L45-L48) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L103-L118) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L120-L123) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L213-L214)

The same sloughing term enters the plaque balance and the live biomass balance. The active update floors the net plaque change at zero, so sloughing can offset new accumulation but cannot deplete stored plaque through this balance. The reactivation branch resets the plaque pool to zero. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L159) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306)

The following excerpt comes from [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L224).

```fortran
    !! Respiration rate(kg/ha)  Eq. 4-2   
    rrsp = ctmp * sep(isep)%rsp * biom(j) 

    !! Mortality rate(kg/ha) Eq. 4-3      
    rmort = ctmp * sep(isep)%mrt * biom(j) 

    !! Slough-off rate(kg/ha)      
    rslg = sep(isep)%slg1 * bz_perc(j) ** sep(isep)%slg2 * biom(j) 
            
    
    !! Build up of plqm(kg/ha) Eq.4-5
    ! kg/ha (perday) = kg/ha + dimensionless * m^3/d * mg/l / (1000*ha)
      rplqm = (rmort - rslg) + sep(isep)%plq * qin *                    &                    
                       sepdb(sep(isep)%typ)%tssconcs / (1000. * bza)  
    rplqm = max(0.,rplqm)

    !! Add build up to plqm  ! kg/ha = kg/ha + kg/ha 
      plqm(j) = plqm(j) + rplqm
```

The effluent solids term uses the selected database record's total suspended solids concentration and the HRU area. The inflow volume comes from `qstemm`. A pinned-source search found only zero initialization and reset assignments for `qstemm`, leaving the effluent solids term at zero in this revision. This is a suspected bug in `43ce5456`. [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L9) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L109) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L43-L51)

The system coefficients and effluent concentrations are read into separate records. [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) [septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L49)

| Input | How SWAT+ uses it |
| --- | --- |
| [Respiration coefficient](../../../../introduction-1/structural-practices/septic.str/resp.md), [mortality coefficient](../../../../introduction-1/structural-practices/septic.str/mort.md) | Supply `rsp` and `mrt` for daily losses from live biomass. Mortality also feeds plaque. |
| [Sloughing coefficient](../../../../introduction-1/structural-practices/septic.str/slough1.md), [sloughing exponent](../../../../introduction-1/structural-practices/septic.str/slough2.md) | Supply `slg1` and `slg2` for the percolation-depth and biomass calculation. |
| [Solids-to-plaque coefficient](../../../../introduction-1/structural-practices/septic.str/tds_conv.md), [total suspended solids](../../../../introduction-1/databases/septic.sep/tss.md), [septic type](../../../../introduction-1/structural-practices/septic.str/typ.md) | Supply `plq` and the selected `tssconcs`. The coefficient's input label refers to dissolved solids. The code multiplies it by suspended solids. |
| [Drainfield area](../../../../introduction-1/structural-practices/septic.str/area.md), [per-capita effluent flow](../../../../introduction-1/databases/septic.sep/q_rate.md) | The plaque calculation uses HRU area. The database flow field is read, but the inflow-depth variable remains zero. |
| [Operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [start year](../../../../introduction-1/structural-practices/septic.str/yr.md) | Control the active balance and its start date through the operation and year checks. |

#### Equation-to-code status

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Respiration and mortality, Eqs. (2) and (3) | Direct | The daily coefficients multiply live biomass, with the temperature multiplier fixed at one. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L211) |
| Pore-velocity sloughing, Eq. (4) | Modified | Uses the stored percolation depth in place of pore velocity and multiplies the result by live biomass. A day without an active routing update can reuse the stored depth. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L213-L214) [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) |
| Plaque balance, Eq. (5) | Modified | Uses HRU area, one effluent record's suspended solids, and the modified sloughing term. The zero inflow makes the solids term inactive. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L109) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L120-L123) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224) |
| Nonnegative daily plaque increment | Code-only safeguard | Floors the increment at zero before adding it to stored plaque. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L219-L224) |
| Continuous temperature correction described by Jeong et al. (2011), their Eq. (2) | Not implemented | The temperature expression is commented out. The separate above-freezing call gate is active. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) |

### Changes from SWAT 2009

SWAT+ uses percolation depth and live biomass for sloughing, and HRU area and suspended solids for the effluent contribution to plaque. Equation (5) above expresses the historical balance in daily masses. The original permits a net plaque loss when sloughing exceeds the gains. The pinned implementation floors that daily change. [TR-406, pp. 396–397](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=423)

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), SWAT 2009 Eqs. (2)–(5), is listed in the [theory references](../../../references.md). [TR-406, pp. 396–397](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=423)
- **Tier A (Primary checked).** Siegrist et al. (2005), Eqs. 4-2 through 4-5, is listed in the [theory references](../../../references.md). Its earlier respiration and mortality equations scale biomass by pore volume. [Project WU-HT-00-27, p. 4-4](https://decentralizedwater.waterrf.org/documents/WU-HT-00-27/WUHT0027_Composite.pdf#page=86)
- **Tier A (Primary checked).** Jeong et al. (2011), Eqs. (1)–(3), gives the SWAT biomass balance, temperature correction, and plaque balance. This paper is missing from the [theory references](../../../references.md). [Transactions of the ASABE, pp. 1694–1695](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf#page=3)
- **Tier E (Code-only safeguard).** The zero floor on daily plaque accumulation comes from the pinned source. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L219-L224)
