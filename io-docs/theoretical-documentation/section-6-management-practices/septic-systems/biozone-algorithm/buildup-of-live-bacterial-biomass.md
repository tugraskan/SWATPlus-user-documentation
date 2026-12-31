# Buildup of Live Bacterial Biomass

The biozone forms as a biologically active layer near the infiltrative surface of a soil absorption field, sustained by microorganisms consuming organic matter—represented as biochemical oxygen demand (BOD)—in septic tank effluent (Figure 6:4-1). Treating the biozone as a control volume, the daily net change in live bacterial biomass equals growth from BOD consumption minus losses from respiration, mortality, and sloughing:

$$
\Delta B =
\alpha \frac{\left(\sum Q_{\text{eff}} C_{\text{in}} - Q_{\text{perc}} C_{\text{out}}\right)\Delta t}{1000 A}
- R_{\text{resp}} - R_{\text{mort}} - R_{\text{slough}}
\qquad \text{(1)}
$$

where:

* $\Delta B$ is the net daily change in live bacterial biomass (kg/ha),
* $\alpha$ is the live biomass yield per unit mass of BOD consumed (kg/kg),
* $Q_{\text{eff}}$ is the effluent inflow rate from each contributing system ($\text{m}^3$/day),
* $C_{\text{in}}$ is the BOD concentration in the septic tank effluent (mg/L),
* $Q_{\text{perc}}$ is the percolation outflow rate from the biozone ($\text{m}^3$/day),
* $C_{\text{out}}$ is the biozone BOD concentration leaving in percolation (mg/L),
* $\Delta t$ is the daily time step (1 day),
* $A$ is the area used to normalize mass per hectare (ha),
* $1000$ converts volume–concentration products ($\text{m}^3 \cdot \text{mg/L} = \text{g}$) to kilograms, and
* $R_{\text{resp}}$, $R_{\text{mort}}$, and $R_{\text{slough}}$ are the daily biomass losses to respiration, mortality, and sloughing, respectively (kg/ha; defined in [Fate and Transport of Bacterial Biomass](fate-and-transport-of-bacterial-biomass.md)).

![Figure 6:4-1. Cross section of a septic absorption trench showing 150 mm soil cover, 50 mm gravel above a 100 mm perforated pipe, 150 mm gravel below the pipe, a 20 mm biomat layer, and a 300 mm biozone effects layer above groundwater.](../../../../.gitbook/assets/new.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Net live biomass balance $\Delta B$ | (1) | Modified in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306); uses HRU area, post-decay BOD `bode` for export concentration, and zero `qstemm` inflow (suspected defect). |
| Continuous temperature multiplier (Jeong et al., 2011) | Not implemented | Commented out in [`sep_biozone.f90#L112-L115`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) (`ctmp = 1.`); temperature gating (`> 0 °C`) and subsoil warming toward `10 °C` operate separately. |
| Daily biomass increment floor | Code-only safeguard | [`sep_biozone.f90#L303`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L303) floors `rbiom(j)` at `1.e-06` kg/ha, forcing positive growth on every active call. |

#### Daily balance and temperature handling

[`sep_biozone.f90#L104-L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L125) converts effluent (`qstemm`) and percolation (`bz_perc`) depths to daily volumes using HRU area (`bza`). In the active branch, [`sep_biozone.f90#L169-L189`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L189) adds effluent BOD to `bio_bod`, divides by initial volume `qi` to compute mixed concentration `bodi`, and computes post-decay `bode` ([`#L239-L246`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L239-L246)). After computing the loss terms (`#L207-L214`), [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) updates live biomass:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306)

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

Although `ctmp = 1.` disables continuous temperature scaling inside `sep_biozone`, [`hru_control.f90#L416-L419`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L416-L419) skips the routine at or below `0 °C`, and [`stmp_solt.f90#L131-L138`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138) warms soil layers at or below the biozone toward `10 °C` (`10. - (10. - tmp) * 0.1`). Because `qstemm` has only zero assignments ([`allocate_parms.f90#L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L51), [`zero1.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48)), `qin` stays zero and `rbiom` hits its `1.e-06` floor (recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md)). Failure reset clears `biom(j)` to zero ([`sep_biozone.f90#L152-L156`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L156)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Effluent BOD concentration $C_{\text{in}}$ | `sepdb(sep(isep)%typ)%bodconcs` | Input ([bod](../../../../introduction-1/databases/septic.sep/bod.md), [typ](../../../../introduction-1/structural-practices/septic.str/typ.md)) |
| Biomass yield $\alpha$ and BOD decay | `bod_conv`, `bod_decay` (`bod_dc`) | Input ([bod_conv](../../../../introduction-1/structural-practices/septic.str/bod_conv.md), [bod_decay](../../../../introduction-1/structural-practices/septic.str/bod_decay.md)) |
| Respiration and mortality losses $R_{\text{resp}}, R_{\text{mort}}$ | `rsp`, `mrt` | Input ([resp](../../../../introduction-1/structural-practices/septic.str/resp.md), [mort](../../../../introduction-1/structural-practices/septic.str/mort.md)) |
| Sloughing loss $R_{\text{slough}}$ | `slg1`, `slg2`, `bz_perc(j)` | Input ([slough1](../../../../introduction-1/structural-practices/septic.str/slough1.md), [slough2](../../../../introduction-1/structural-practices/septic.str/slough2.md)) |

### Changes from SWAT 2009

* Equation (1) writes the SWAT 2009 daily live-biomass balance explicitly per hectare with its unit-conversion factor.
* SWAT+ adds a minimum daily biomass increment floor of $10^{-6}$ kg/ha and uses post-decay BOD concentration in the percolation export term, while leaving the temperature multiplier described by Jeong et al. (2011) inactive.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.1, Eq. (1), and Figure 6:4-1, pp. 395–396. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 395–396](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=422).
* Jeong et al. (2011), *Transactions of the ASABE* 54(5):1693–1704, Eqs. (1)–(2), describes the SWAT biozone adaptation with temperature scaling ([PDF](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf); [theory references](../../../references.md)).
* Siegrist et al. (2005), Project No. WU-HT-00-27, provides the underlying biozone model (included in the [theory references](../../../references.md)).
