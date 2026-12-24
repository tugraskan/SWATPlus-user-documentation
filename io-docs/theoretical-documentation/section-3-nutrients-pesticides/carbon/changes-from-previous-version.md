# Changes from previous version

SWAT+ provides two active modes for simulating soil organic matter (SOM) and nutrient mineralization: the traditional static organic N and P routine inherited from earlier SWAT versions and the dynamic five-pool CENTURY/SWAT-C carbon model. The earlier single-pool C-FARM option is reserved in the control codes but is not implemented.

In the static mode, SWAT+ tracks separate soil organic N pools (fresh, active humic, and stable humic) and soil organic P pools (fresh and humic) without simulating explicit soil organic C pools or residue/manure C mass balances. Residue decomposition in static mode allocates $20\%$ of decomposed residue N and P to humic N or P and $80\%$ directly to soil nitrate ($\text{NO}_{3}^{-}$) and labile mineral P, with no mineral N or P immobilization during decomposition.

In the active CENTURY/SWAT-C mode, SWAT+ explicitly tracks surface plant residue and five below-ground organic pools per soil layer (structural litter, metabolic litter, microbial biomass, slow humus, and passive humus), along with structural lignin mass and C, N, and P contents. Several key process differences distinguish the CENTURY/SWAT-C implementation from the static model:

* **Mineralization to ammonium and sequential immobilization:** Net organic N mineralization releases ammonium ($\text{NH}_{4}^{+}$) directly rather than nitrate ($\text{NO}_{3}^{-}$). When residue decomposition creates net microbial N demand (negative net mineralization), microbes immobilize $\text{NH}_{4}^{+}$ first and draw from $\text{NO}_{3}^{-}$ only to satisfy any remaining demand before nitrification runs.
* **Persistent tillage acceleration:** Tillage operations trigger a multi-day enhancement period in the top disturbed soil layers, during which soil organic matter decomposition is accelerated while cumulative tillage persistence decays daily over a user-defined duration.
* **Coupled carbon–nitrogen runoff transport:** In addition to sediment-bound organic N and organic P transport, the dynamic carbon model calculates daily soil organic C loss with surface runoff, lateral flow, vertical percolation, and eroded sediment on wet days (see [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md)).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Tillage effect day counter | — | New in SWAT+. Increments `tillage_days(ihru)` daily when active and resets `tillage_switch` and `tillagef_tillmix` once `till_eff_days` is reached. |
| Ammonification & $\text{NH}_{4}^{+}$ immobilization | — | Active for `cswat == 2`. Net mineralization adds `rnmn` to `mn(k)%nh4`; net immobilization depletes `mn(k)%nh4` before `mn(k)%no3`, occurring prior to `nut_nitvol`. |
| CENTURY humus P mineralization | — | Active for `cswat == 2`. Releases soluble P from `hp(k)%p` to `mp(k)%lab` in proportion to normalized slow + passive humic N mineralization `(hsnta + hpnta)`. |
| Organic C/N sediment & runoff dispatch | — | Direct branch in `hru_control`: `cswat == 0` calls `nut_orgn`, whereas `cswat == 2` calls `nut_orgnc2`. |

This page owns the daily tillage persistence counter update, the post-scaling CENTURY ammonification, preferential $\text{NH}_{4}^{+}$/$\text{NO}_{3}^{-}$ immobilization, and humus P mineralization block, and the HRU runoff dispatch switch contrasting static (`cswat == 0`) versus dynamic (`cswat == 2`) organic C and N transport. Residue decomposition and pool transformation equations are owned by [Sub-model Description](sub-model-description.md); runoff organic N/C transport equations are owned by [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md).

The daily tillage-persistence timer when `bsn_cc%cswat == 2` is updated in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L146-L159):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L146-L159)

```fortran
      if (bsn_cc%cswat == 2) then
        if (tillage_switch(ihru) .eq. 1) then
          if (tillage_days(ihru) .ge. till_eff_days) then
            ! no more tillage effect from last tillage.
            tillage_switch(ihru) = 0
            tillage_days(ihru) = 0
            do ly = 1,soil(j)%nly
              soil(j)%ly(ly)%tillagef_tillmix = 0.0
            enddo
          else
            tillage_days(ihru) = tillage_days(ihru) + 1
          end if
        end if
      end if
```

Net organic N mineralization to $\text{NH}_{4}^{+}$, preferential immobilization from $\text{NH}_{4}^{+}$ then $\text{NO}_{3}^{-}$, and CENTURY humus P mineralization are executed in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L708-L739):

[`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L708-L739)

```fortran
              !! rnmn > 0 -> net mineralization: organic n is released to the mineral
              !!             pool as ammonium (ammonification). no3 is not touched.
              !! rnmn < 0 -> net immobilization: microbes assimilate ammonium
              !!             preferentially, drawing no3 only after nh4 is exhausted
              !!             (century/daycent convention), clipped at what is available.
              !! NOTE on ordering: hru_control calls cbn_zhang2 BEFORE nut_nitvol, so
              !! immobilization gets first claim on nh4 each day and nitrification only
              !! sees what is left. That is a deliberate ordering choice, not a law.
              !! The clips below should be unreachable - reduc (above) already limits
              !! demand to wmin = no3 + nh4 + sum - but trnn is recomputed after reduc
              !! is applied, so the bound is approximate. Kept as a safety net.
              if (rnmn > 0.) then
                soil1(j)%mn(k)%nh4 = soil1(j)%mn(k)%nh4 + rnmn
              else
                imm_dmd = -rnmn
                imm_nh4 = Min(imm_dmd, soil1(j)%mn(k)%nh4)
                soil1(j)%mn(k)%nh4 = soil1(j)%mn(k)%nh4 - imm_nh4
                imm_no3 = Min(imm_dmd - imm_nh4, soil1(j)%mn(k)%no3)
                soil1(j)%mn(k)%no3 = soil1(j)%mn(k)%no3 - imm_no3
                !! rnmn reduced to the immobilization actually satisfied
                rnmn = -(imm_nh4 + imm_no3)
              end if

	          ! calculate p flows
              ! compute humus mineralization on active organic p
              hmp_rate = 1.4 * (hsnta + hpnta) / (soil1(j)%hs(k)%n + soil1(j)%hp(k)%n + 1.e-6)

              !hmp_rate = 1.4* (hsnta )/(soil1(j)%hs(k)%n + soil1(j)%hp(k)%n + 1.e-6)
              hmp = hmp_rate * soil1(j)%hp(k)%p
              hmp = min(hmp, soil1(j)%hp(k)%p)
              soil1(j)%hp(k)%p = soil1(j)%hp(k)%p - hmp
              soil1(j)%mp(k)%lab = soil1(j)%mp(k)%lab + hmp
```

On wet days with surface runoff and sediment transport, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L530-L537) dispatches organic N loss (`nut_orgn`) under static carbon or coupled organic C and N transport (`nut_orgnc2`) under CENTURY/SWAT-C:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L530-L537)

```fortran
            if (bsn_cc%cswat == 0) then
              call nut_orgn
            end if

            !! SWAT-C Xuesong -- c and organic n in runoff
            if (bsn_cc%cswat == 2) then
              call nut_orgnc2
            end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Tillage persistence duration ($\text{d}$) | `till_eff_days` | [`till\_eff\_days`](../../../introduction-1/carbon/carbon.bsn/till_eff_days.md) in `carbon.bsn` |
| Tillage activity flag & elapsed days | `tillage_switch(ihru)`, `tillage_days(ihru)` | Set on tillage operations; reset after `till_eff_days` |
| Net organic N mineralization / demand ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$) | `rnmn` | `sum - trnn` from CENTURY N supply minus demand; see [Sub-model Description](sub-model-description.md) |
| Soil layer ammonium and nitrate ($\text{kg N}\,\text{ha}^{-1}$) | `soil1(j)%mn(k)%nh4`, `soil1(j)%mn(k)%no3` | Initialized per layer; updated daily before `nut_nitvol` |
| CENTURY humus P mineralization ($\text{kg P}\,\text{ha}^{-1}\,\text{d}^{-1}$) | `hmp` | Transfers from `hp(k)%p` to `mp(k)%lab` |
| Static vs. CENTURY runoff C/N dispatch | `nut_orgn` vs. `nut_orgnc2` | Runoff loss equations owned by [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md) |

### Changes from SWAT 2009

* Relative to the earlier SWAT static N/P routines and the unimplemented one-pool C-FARM description of Kemanian and Stöckle (2010), SWAT+ uses the five-pool CENTURY/SWAT-C scheme (`cswat = 2`), directing net mineralization to $\text{NH}_{4}^{+}$ ahead of nitrification, applying preferential $\text{NH}_{4}^{+} \rightarrow \text{NO}_{3}^{-}$ immobilization, tracking multi-day tillage decay, and dispatching `nut_orgnc2` for organic C and N transport.

### Related literature

* Kemanian, A. R., and C. O. Stöckle. (2010). C-Farm: A simple model to estimate the carbon balance of soil profiles. *European Journal of Agronomy*, 32, 22–29.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Parton, W. J., J. W. B. Stewart, and C. V. Cole. (1988). Dynamics of C, N, P and S in grassland soils: A model. *Biogeochemistry*, 5, 109–131.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
