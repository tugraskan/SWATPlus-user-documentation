# Nitrogen, BOD, Fecal Coliform

Microorganisms in the biozone transform nitrogen species, consume biochemical oxygen demand (BOD), and attenuate fecal coliform bacteria. Nitrification converts ammonium nitrogen to nitrate nitrogen, denitrification removes nitrate nitrogen from the soil pool, and die-off reduces viable fecal coliform counts.

Following SWAT 2009, these transformations are represented by first-order decay over a daily step:

$$
C_{k,\text{end}} = C_{k,i} \exp(-K_{k}\Delta t) \qquad \text{(13)}
$$

where:

* $C_{k,\text{end}}$ is the concentration of constituent $k$ in the biozone at the end of the day (mg/L for dissolved constituents or CFU/100 mL for fecal coliform),
* $C_{k,i}$ is the concentration of constituent $k$ at the beginning of the day (same units),
* $K_{k}$ is the first-order reaction rate for constituent $k$ ($\text{day}^{-1}$), and
* $\Delta t$ is the reaction interval (days).

The first-order reaction rate scales linearly with live bacterial biomass normalized by biozone pore volume, allowing parameters calibrated at column scale to be applied at watershed scale:

$$
K_{k} = K_{1,k}\,\frac{A_{d} B}{\phi_{0} V_{\text{bz}}} \qquad \text{(14)}
$$

where:

* $K_{k}$ is the first-order reaction rate ($\text{day}^{-1}$),
* $K_{1,k}$ is the constituent-specific reaction coefficient ($\text{m}^3$/kg biomass per day when expressed on a daily step),
* $A_{d}$ is the drainfield area (ha),
* $B$ is the live bacterial biomass per unit area (kg/ha),
* $\phi_{0}$ is the initial biozone porosity (dimensionless), and
* $V_{\text{bz}}$ is the bulk volume of the biozone ($\text{m}^3$).

The four constituent-specific reaction coefficients defined in Neitsch et al. (2011, p. 400) are:

| Symbol | Reaction coefficient |
| --- | --- |
| $K_{1,\text{nitr}}$ | Nitrification rate coefficient |
| $K_{1,\text{denitr}}$ | Denitrification rate coefficient |
| $K_{1,\text{BOD}}$ | BOD decay rate coefficient |
| $K_{1,\text{fecal}}$ | Fecal coliform bacteria decay rate coefficient |

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| First-order reaction $C_{k,\text{end}}$ | (13) | Direct in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L241-L268) on a 1-day step for BOD concentration, fecal coliform counts, and ammonium/nitrate masses (kg/ha). |
| Biomass-normalized rate $K_{k}$ | (14) | Modified in [`sep_biozone.f90#L104-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L108) and [`#L238-L266`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L266); HRU area `bza` cancels between numerator and `bz_vol`. |
| Effluent mixing and loads | Modified | [`sep_biozone.f90#L117-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L121), [`#L169-L189`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L189), and [`#L233-L236`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L236) receive zero `qstemm` inflow (suspected defect); existing soil N pools still react. |
| Ammonium percolation | Code-only safeguard | [`sep_biozone.f90#L259-L263`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) moves `0.2 * qout / qi * nh4` (capped at `0.5 * nh4`) to `bz_lyr + 1`. |
| Rate bounds and dry-volume guards | Code-only safeguard | Floors all rates at `0.` and caps `bod_rt` at `4.` ([`sep_biozone.f90#L242-L266`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L242-L266)); `qi == 0` and zero-storage mixing denominators are unguarded. |

#### Daily loading and reaction sequence

[`sep_read.f90#L42-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) and [`septic_parm_read.f90#L44-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) populate the structural and effluent records ([`septic_data_module.f90#L5-L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L16), [`#L28-L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L28-L40)). On active days above freezing ([`hru_control.f90#L414-L419`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)), [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L268) mixes fecal coliform, computes the biomass-normalized factor `rtrate`, decays BOD and fecal coliform, nitrifies ammonium to nitrate, percolates a fraction of ammonium downward, and denitrifies nitrate:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L268)

```fortran
    !! Add STE f.coli concentration by volumetric averaging
      xx = 10.* soil(j)%phys(bz_lyr)%st * bza / (qin                       &
           + 10.* soil(j)%phys(bz_lyr)%st * bza)
    fcoli(j) = fcoli(j) * xx + sepdb(sep(isep)%typ)%fcolis * (1.- xx)      ! J.Jeong 3/09/09

    !! nutrients reaction rate (Equation 4-13)
    rtrate =  biom(j) * bza / (bz_vol * soil(j)%phys(bz_lyr)%por)

    !! BOD (kg/ha) 4-14 !
    bod_rt = max(0.,sep(isep)%bod_dc * rtrate)      !bod
      if (bod_rt>4) bod_rt=4
    rbod = bodi * (1.- Exp(-bod_rt))
      bode = bodi - rbod                    !mg/l
    bio_bod(j) = bode * (soil(j)%phys(bz_lyr)%st * 10)/1000. !kg/ha

    !! Fecal coliform(cfu/100ml) Eq 4-14, J.Jeong 3/09/09
    fcoli_rt = max(0.,sep(isep)%fecal * rtrate)     !fecal coliform
    rfcoli = fcoli(j) * (1.- exp(-fcoli_rt))
    fcoli(j) = fcoli(j) - rfcoli

    !! change in nh3 & no3 in soil pools due to nitrification(kg/ha) Eq.4-13, 4-14
    ntr_rt = max(0.,sep(isep)%nitr * rtrate)            !nitrification
    rnit = soil1(j)%mn(bz_lyr)%nh4 * (1. - Exp(-ntr_rt)) !! J.Jeong 4/03/09
    soil1(j)%mn(bz_lyr)%nh4 = soil1(j)%mn(bz_lyr)%nh4 - rnit    !J.Jeong 3/09/09
    soil1(j)%mn(bz_lyr)%no3 = soil1(j)%mn(bz_lyr)%no3 + rnit    !J.Jeong 3/09/09

    !ammonium percolation
    nperc = 0.2 * qout / qi * soil1(j)%mn(bz_lyr)%nh4
    nperc = min(nperc,0.5 * soil1(j)%mn(bz_lyr)%nh4)
    soil1(j)%mn(bz_lyr)%nh4 = soil1(j)%mn(bz_lyr)%nh4 - nperc
    soil1(j)%mn(bz_lyr+1)%nh4 = soil1(j)%mn(bz_lyr+1)%nh4 + nperc

    !! denitrification,(kg/ha) Eq 4-14
    dentr_rt = max(0.,sep(isep)%denitr * rtrate)        !denitrification
      rdenit = soil1(j)%mn(bz_lyr)%no3 * (1. - Exp(-dentr_rt))  !J.Jeong 3/09/09
    soil1(j)%mn(bz_lyr)%no3 = soil1(j)%mn(bz_lyr)%no3 - rdenit      !J.Jeong 3/09/09
```

Note that `ctmp = 1.` ([`sep_biozone.f90#L115`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L115)) leaves these reaction rates independent of continuous soil temperature variations above freezing. Suspected defects recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md) include zero `qstemm` inflow, unguarded dry-volume denominators (`qi` at lines 189 and 260, and `qin + 10 * st * bza` at lines 234–235), and `bz_lyr + 1` indexing past the bottom layer when a deep biozone sits in layer `nly`.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Reaction coefficients $K_{1,k}$ | `bod_dc`, `fecal`, `nitr`, `denitr` | Input ([bod_decay](../../../../introduction-1/structural-practices/septic.str/bod_decay.md), [fecal_decay](../../../../introduction-1/structural-practices/septic.str/fecal_decay.md), [nit](../../../../introduction-1/structural-practices/septic.str/nit.md), [denit](../../../../introduction-1/structural-practices/septic.str/denit.md)) |
| Biozone volume $V_{\text{bz}}$ and placement | `bz_vol = thk * bza * 10.`, `dp_bioz` | Input ([thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md)) |
| Effluent BOD, N, and coliform concentrations | `sepdb` fields (`qin = 0` disables loads) | Input ([bod](../../../../introduction-1/databases/septic.sep/bod.md), [nh4_n](../../../../introduction-1/databases/septic.sep/nh4_n.md), [no3_n](../../../../introduction-1/databases/septic.sep/no3_n.md), [no2_n](../../../../introduction-1/databases/septic.sep/no2_n.md), [org_n](../../../../introduction-1/databases/septic.sep/org_n.md), [fcoli](../../../../introduction-1/databases/septic.sep/fcoli.md)) |

### Changes from SWAT 2009

* SWAT+ retains Eqs. (13) and (14) on a 1-day step, evaluating nitrogen transformations directly in mass per hectare (kg/ha), fecal coliform in CFU/100 mL, and BOD via mixed concentration before converting back to kg/ha.
* SWAT+ adds nonnegativity floors on all four rates, a ceiling of 4 $\text{day}^{-1}$ on BOD decay, and fractional ammonium percolation into the underlying soil layer.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.6, Eqs. (13)–(14), pp. 399–400. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 399–400](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=426).
* Siegrist et al. (2005), Project No. WU-HT-00-27, provides the underlying biozone model (included in the [theory references](../../../references.md)).
