# Sub-model Description

In SWAT+, active dynamic soil carbon cycling simulates surface crop residue breakdown, partitioning of soil crop residues into litter fractions, and daily turnover of five interacting below-ground organic pools per soil layer: structural litter, metabolic litter, microbial biomass, slow humus, and passive humus. The formulation follows the SWAT-C implementation of the CENTURY approach (Zhang et al., 2013). Initialization of these carbon, nitrogen, and phosphorus pools is described in [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md).

The daily calculation is described in three parts:

* [Residue Decomposition and Partitioning](residue-decomposition-and-partitioning.md)
* [Environmental and Tillage Factors](environmental-and-tillage-factors.md)
* Pool turnover, nitrogen coupling and soil respiration, on this page

### Pool turnover, nitrogen coupling, and soil respiration

Potential daily carbon decomposition from structural litter ($C_{\text{str,p}}$), metabolic litter ($C_{\text{met,p}}$), microbial biomass ($C_{\text{bm,p}}$), slow humus ($C_{\text{hs,p}}$), and passive humus ($C_{\text{hp,p}}$) is proportional to pool size, base transformation rate, and $c_{s}$ (with structural decay further attenuated by lignin fraction $r_{\text{L}}$ and microbial turnover scaled by surface/sand texture factor $x_{\text{bm}}$):

$$C_{\text{str,p}} = k_{\text{str}}\,c_{s}\,\exp(-3\,r_{\text{L}})\,C_{\text{str}}, \qquad C_{\text{met,p}} = k_{\text{met}}\,c_{s}\,C_{\text{met}} \qquad \text{3:5.1.1}$$

where:

* $C_{\text{str,p}}$ and $C_{\text{met,p}}$ are the potential daily carbon decomposition fluxes from structural and metabolic litter ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $k_{\text{str}}$ and $k_{\text{met}}$ are the optimum daily structural and metabolic transformation rate constants ($\text{d}^{-1}$),
* $c_{s}$ is the combined daily environmental decay scalar (dimensionless),
* $r_{\text{L}}$ is the structural lignin fraction (dimensionless), and
* $C_{\text{str}}$ and $C_{\text{met}}$ are the structural and metabolic litter carbon masses ($\text{kg C}\,\text{ha}^{-1}$).

$$C_{\text{bm,p}} = k_{\text{bm}}\,x_{\text{bm}}\,c_{s}\,C_{\text{bm}}, \qquad C_{\text{hs,p}} = k_{\text{hs}}\,c_{s}\,C_{\text{hs}}, \qquad C_{\text{hp,p}} = k_{\text{hp}}\,c_{s}\,C_{\text{hp}} \qquad \text{3:5.1.2}$$

where:

* $C_{\text{bm,p}}$, $C_{\text{hs,p}}$, and $C_{\text{hp,p}}$ are the potential daily carbon decomposition fluxes from microbial biomass, slow humus, and passive humus ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $k_{\text{bm}}$, $k_{\text{hs}}$, and $k_{\text{hp}}$ are the optimum daily microbial, slow humus, and passive humus transformation rate constants ($\text{d}^{-1}$),
* $x_{\text{bm}}$ is the surface-versus-subsurface microbial texture multiplier (dimensionless),
* $c_{s}$ is the combined daily environmental decay scalar (dimensionless), and
* $C_{\text{bm}}$, $C_{\text{hs}}$, and $C_{\text{hp}}$ are the microbial, slow humus, and passive humus carbon masses ($\text{kg C}\,\text{ha}^{-1}$).

Potential N decay from each pool is calculated proportionally to its C:N ratio.

Each donor-to-receiver pool transformation imposes an N demand governed by the receiver C:N stoichiometry (microbial, slow, and passive N:C ratios). The N supply ($S_{\text{N}}$) is the available mineral N plus the N released by the transformations that have surplus. If total N demand ($D_{\text{N}}$) exceeds $S_{\text{N}}$, all N-limited transformations scale uniformly by $f_{\text{red}} = S_{\text{N}} / D_{\text{N}}$ (otherwise $f_{\text{red}} = 1$). Across each donor pool $A$ and receiver pool $B$, actual carbon transfer ($C_{A \rightarrow B}$) and associated $\text{CO}_{2}$ loss ($C_{\text{CO}_{2}, A}$) determine nitrogen flow ($N_{A \rightarrow B}$), mineralization ($M_{A \rightarrow B}$), or immobilization ($I_{A \rightarrow B}$):

$$N_{A \rightarrow B} = N_{A}\frac{C_{A \rightarrow B}}{C_{A}}, \qquad N_{\text{CO}_{2}, A} = N_{A}\frac{C_{\text{CO}_{2}, A}}{C_{A}} \qquad \text{3:5.1.3}$$

where:

* $N_{A \rightarrow B}$ is the nitrogen transferred from donor pool $A$ to receiver pool $B$ ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $N_{\text{CO}_{2}, A}$ is the nitrogen released alongside carbon dioxide respiration ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $N_{A}$ and $C_{A}$ are the nitrogen and carbon masses in donor pool $A$ ($\text{kg}\,\text{ha}^{-1}$), and
* $C_{A \rightarrow B}$ and $C_{\text{CO}_{2}, A}$ are the actual transformed carbon and mineralized $\text{CO}_{2}$ carbon ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$).

$$I_{A \rightarrow B} = \max\!\left(0,\,\frac{C_{A \rightarrow B}}{\text{C:N}_{B}} - N_{A \rightarrow B}\right), \qquad M_{A \rightarrow B} = N_{\text{CO}_{2}, A} + \max\!\left(0,\,N_{A \rightarrow B} - \frac{C_{A \rightarrow B}}{\text{C:N}_{B}}\right) \qquad \text{3:5.1.4}$$

where:

* $I_{A \rightarrow B}$ is the nitrogen immobilization flux ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $M_{A \rightarrow B}$ is the nitrogen mineralization flux ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $\text{C:N}_{B}$ is the target carbon-to-nitrogen ratio of receiving pool $B$ (dimensionless), and
* $C_{A \rightarrow B}$, $N_{A \rightarrow B}$, and $N_{\text{CO}_{2}, A}$ are as defined above ($\text{kg}\,\text{ha}^{-1}\,\text{d}^{-1}$).

Resulting net N mineralization/immobilization updates mineral $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$ as detailed in [Changes from previous version](changes-from-previous-version.md).

Daily soil $\text{CO}_{2}$ respiration ($R_{\text{CO}_{2}}$), total organic carbon ($C_{\text{tot}}$), and sequestered humic carbon ($C_{\text{seq}}$) per layer are summed across active flows and updated pools:

$$R_{\text{CO}_{2}} = 0.3\,C_{\text{lsl,a}} + \alpha_{1,\text{CO}_{2}}\left(C_{\text{lsln,a}} + C_{\text{met,a}}\right) + \alpha_{\text{bm,CO}_{2}}\,C_{\text{bm,a}} + \alpha_{\text{hs,CO}_{2}}\,C_{\text{hs,a}} + \alpha_{\text{hp,CO}_{2}}\,C_{\text{hp,a}} \qquad \text{3:5.1.5}$$

where:

* $R_{\text{CO}_{2}}$ is the daily soil $\text{CO}_{2}$ carbon respiration ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $C_{\text{lsl,a}}$, $C_{\text{lsln,a}}$, $C_{\text{met,a}}$, $C_{\text{bm,a}}$, $C_{\text{hs,a}}$, and $C_{\text{hp,a}}$ are the actual daily decomposed carbon fluxes from lignin structural, non-lignin structural, metabolic, microbial, slow, and passive pools ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$), and
* $\alpha_{1,\text{CO}_{2}}$, $\alpha_{\text{bm,CO}_{2}}$, $\alpha_{\text{hs,CO}_{2}}$, and $\alpha_{\text{hp,CO}_{2}}$ are the respired carbon fractions of each pathway (dimensionless).

$$C_{\text{tot}} = C_{\text{str}} + C_{\text{met}} + C_{\text{bm}} + C_{\text{hs}} + C_{\text{hp}}, \qquad C_{\text{seq}} = C_{\text{bm}} + C_{\text{hs}} + C_{\text{hp}} \qquad \text{3:5.1.6}$$

where:

* $C_{\text{tot}}$ is the total soil organic carbon in the layer ($\text{kg C}\,\text{ha}^{-1}$),
* $C_{\text{seq}}$ is the sequestered humic and microbial carbon in the layer ($\text{kg C}\,\text{ha}^{-1}$), and
* $C_{\text{str}}$, $C_{\text{met}}$, $C_{\text{bm}}$, $C_{\text{hs}}$, and $C_{\text{hp}}$ are the layer pool carbon masses ($\text{kg C}\,\text{ha}^{-1}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5-pool turnover, N scaling & `nut_np_flow` | 3:5.1.1–3:5.1.4 | Active (`cswat == 2`). Computes potential decay, `reduc = min(1., wmin / trnn)`, and pool-to-pool N fluxes and respiration via `nut_np_flow`; see known implementation issues below. |
| Soil respiration & carbon totals | 3:5.1.5, 3:5.1.6 | Active (`cswat == 2`). Accumulates `hsc_d%rsp_c` and updates `soil1(j)%tot(k)%c` and `soil1(j)%seq(k)%c`. |

The equations above are in `nut_np_flow` and `cbn_zhang2`. Denitrification is described in [3:1.4](../chapter-3-1-nitrogen/3-1.4-denitrification.md), pool initialization in [3:1.1.1](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md), and runoff losses of organic carbon and nitrogen in [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md). The daily calling order, mineral nitrogen exchange, humus phosphorus mineralization and runoff calls are shown at the end of this section.

Potential carbon and nitrogen turnover rates for all five pools execute in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L500-L530):

[`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L500-L530)

```fortran
        !     potential transformations structural litter
              org_con%x1 = carbdb(cf_lyr)%str_rate * org_con%cs * exp(-3. * rlr)
              org_tran%lsctp = org_con%x1 * soil1(j)%str(k)%c
              org_tran%lslctp = org_tran%lsctp * rlr
              org_tran%lslnctp = org_tran%lsctp * (1.-rlr)
              org_tran%lsntp=org_con%x1 * soil1(j)%str(k)%n

        !     potential transformations metabolic litter
              org_con%x1 = carbdb(cf_lyr)%meta_rate * org_con%cs
              org_tran%lmctp = soil1(j)%meta(k)%c * org_con%x1
              if (org_tran%lmctp <= 1.e-6) org_tran%lmctp = 0.
              org_tran%lmntp = soil1(j)%meta(k)%n * org_con%x1

        !     potential transformations microbial biomass
              if (k == 1) then
                org_con%x1 = carbdb(cf_lyr)%microb_top_rate * org_con%cs * xbm
              else
                org_con%x1 = carbdb(cf_lyr)%microb_rate * org_con%cs * xbm
              end if
              org_tran%bmctp = soil1(j)%microb(k)%c * org_con%x1
              org_tran%bmntp = soil1(j)%microb(k)%n * org_con%x1

        !     potential transformations slow humus
              org_con%x1 = carbdb(cf_lyr)%hs_rate * org_con%cs
              org_tran%hsctp = soil1(j)%hs(k)%c * org_con%x1
              org_tran%hsntp = soil1(j)%hs(k)%n * org_con%x1

        !     potential transformations passive humus
              org_con%x1 = org_con%cs * carbdb(cf_lyr)%hp_rate
              org_tran%hpctp = soil1(j)%hp(k)%c * org_con%x1
              org_tran%hpntp = soil1(j)%hp(k)%n * org_con%x1
```

Nitrogen supply-versus-demand scaling `reduc` is evaluated in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L595-L600):

[`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L595-L600)

```fortran
              reduc = 1.
        !     reduce demand if supply limits

              if (wmin < trnn) then
                  reduc = wmin / trnn
              end if
```

Each donor-to-receiver nitrogen transfer, immobilization demand, and mineralization flux is computed by [`nut_np_flow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_np_flow.f90#L27-L60) (called in `cbn_zhang2` exclusively for nitrogen; residue and humus P updates are handled separately):

[`nut_np_flow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_np_flow.f90#L27-L60)

```fortran
    IF (E_A .LT. 1.E-6 .OR. C_AtoB .LT. 1.E-6 .OR. C_A .LT. 1.E-6) RETURN

    !Calculating E (N or P) transformed from pool A to pool B by assuming E flow is proportional to C flow
    E_AtoB = E_A * (C_AtoB / C_A)

    !E supply due to CO2 emission during the transformation of C from Pool A to B.
    IF (CO2fromA .LT. 0.) THEN
        EfromCO2 = 0.
    ELSE
        EfromCO2 = E_A * (CO2fromA / C_A)
    ENDIF

    !If C:E ratio of the material transformed from pool A to B is larger than
    !C:E ratio that is permitted by the receiving pool B, then immobilization of
    !N or P is required to lower C:E ratio of the transformed material to meet
    ! the requirement by pool B.
    IF (C_AtoB / E_AtoB .GT. CEtoB) THEN
        !Potential immobilization is calculated as:
        IMM_AtoB = C_AtoB / CEtoB - E_AtoB

    ELSE
        !The amount of E that flows from pool A to pool B is enough to
        !satisfy the condition of the C/E ratio that is allowed to enter
        !pool B. The rest of the E coming from pool A is mineralized.
        MNR_AtoB = E_AtoB - C_AtoB / CEtoB

        !Correct the E flow from pool A to pool B for the E
        !mineralization.
        E_AtoB = E_AtoB - MNR_AtoB
    ENDIF

    !Sum the E released due to CO2 respiration with the E release
    !related to the flow from pool A to B.
    MNR_AtoB = MNR_AtoB + EfromCO2
```

Daily layer $\text{CO}_{2}$ respiration and total and sequestered organic carbon stocks are updated in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L996-L1022):

[`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L996-L1022)

```fortran
              rspc = .3 * lslcta + org_allo(cf_lyr)%a1co2 * (lslncta + lmcta) + org_allo(cf_lyr)%abco2 * bmcta + org_allo(cf_lyr)%asco2 * hscta + &
                     org_allo(cf_lyr)%apco2 * hpcta
              !!rspc_da is accounting variable summarizing co2 emissions from all soil layers
              hsc_d(j)%rsp_c = hsc_d(j)%rsp_c +  rspc

              ! Save the modified no3 and nh4 and rspc
              org_con%no3 = soil1(j)%mn(k)%no3
              org_con%nh4 = soil1(j)%mn(k)%nh4
              org_con%resp = rspc

              ! Save the org_con, org_allo, org_ratio, org_tran values by soil layer
              soil1(j)%org_con_lr(k) = org_con
              soil1(j)%org_allo_lr(k) = org_allo(cf_lyr)
              soil1(j)%org_ratio_lr(k) = org_ratio
              soil1(j)%org_tran_lr(k) = org_tran

              ! Save the the org_flux for each layer and a total per day
              soil1(j)%org_flx_lr(k) = org_flux
              soil1(j)%org_flx_tot = soil1(j)%org_flx_tot + soil1(j)%org_flx_lr(k)

              !!update other variables used in swat
              !!==================================
              !soil1(j)%tot(k)%m = soil1(j)%str(k)%m + soil1(j)%meta(k)%m
              !soil1(j)%tot(k)%c = 100. * (soil1(j)%hs(k)%c + soil1(j)%hp(k)%c + soil1(j)%microb(k)%c) / sol_mass
              ! soil1(j)%tot(k)%c = soil1(j)%hs(k)%c + soil1(j)%hp(k)%c + soil1(j)%microb(k)%c
              soil1(j)%tot(k)%c = soil1(j)%str(k)%c + soil1(j)%meta(k)%c + soil1(j)%hp(k)%c + soil1(j)%hs(k)%c + soil1(j)%microb(k)%c
              soil1(j)%seq(k)%c = soil1(j)%hp(k)%c + soil1(j)%hs(k)%c + soil1(j)%microb(k)%c
```

#### Daily call order, and mineral nitrogen exchange

When dynamic carbon cycling is enabled (`bsn_cc%cswat == 2`, with tillage selector [`idc\_till`](../../../introduction-1/basin-1/codes.bsn/idc_till.md)), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L404) invokes biological mixing and the three daily CENTURY transformation routines after grazing and before nitrification:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L404)

```fortran
        if (bsn_cc%cswat == 2) then
          if (bmix_eff > 1.e-6 ) call mgt_biomix (ihru, bmix_eff)
          !! compute surface residue decomposition for each plant in community
          call cbn_surfrsd_decomp
          !! compute soil residue (roots and tilled in) decomposition
          call cbn_rsd_transfer      ! added by JC and FG, modified from nut_minrln.f90 and modified by fg to transfer soil residue to meta, str, lig
          !! compute mineralization and carbon pool transformations
          call cbn_zhang2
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

Humus phosphorus mineralization ([`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L732-L739)) calculates its rate from the nitrogen released by both the slow and passive humus pools, but takes phosphorus only from the passive pool (see known implementation issues below).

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
| $C_{\text{str,p}}$, $C_{\text{met,p}}$, $C_{\text{bm,p}}$, $C_{\text{hs,p}}$, $C_{\text{hp,p}}$ | `org_tran%lsctp`, `%lmctp`, `%bmctp`, `%hsctp`, `%hpctp` | Potential daily pool C turnover fluxes ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$) |
| $k_{\text{str}}$, $k_{\text{met}}$, $k_{\text{bm}}$, $k_{\text{hs}}$, $k_{\text{hp}}$, $x_{\text{bm}}$ | `carbdb(cf_lyr)%str_rate`, `%meta_rate`, `%microb_top_rate` / `%microb_rate`, `%hs_rate`, `%hp_rate`, `xbm` | [`r\_str\_rate`](../../../introduction-1/carbon/carbon.bsn/r_str_rate.md), [`r\_meta\_rate`](../../../introduction-1/carbon/carbon.bsn/r_meta_rate.md), [`r\_microb\_top\_rate`](../../../introduction-1/carbon/carbon.bsn/r_microb_top_rate.md), [`r\_microb\_rate`](../../../introduction-1/carbon/carbon.bsn/r_microb_rate.md), [`r\_hs\_rate`](../../../introduction-1/carbon/carbon.bsn/r_hs_rate.md), [`r\_hp\_rate`](../../../introduction-1/carbon/carbon.bsn/r_hp_rate.md) |
| $C_{\text{str}}$, $C_{\text{met}}$, $C_{\text{bm}}$, $C_{\text{hs}}$, $C_{\text{hp}}$ | `soil1(j)%str(k)%c`, `%meta(k)%c`, `%microb(k)%c`, `%hs(k)%c`, `%hp(k)%c` | Active soil organic pool carbon stocks ($\text{kg C}\,\text{ha}^{-1}$) |
| $N_{A \rightarrow B}$, $N_{\text{CO}_{2}, A}$, $N_{A}$, $C_{A}$, $C_{A \rightarrow B}$, $C_{\text{CO}_{2}, A}$, $I_{A \rightarrow B}$, $M_{A \rightarrow B}$, $\text{C:N}_{B}$ | `E_AtoB`, `EfromCO2`, `E_A`, `C_A`, `C_AtoB`, `CO2fromA`, `IMM_AtoB`, `MNR_AtoB`, `CEtoB` | Donor-to-receiver transformation stoichiometry in `nut_np_flow` |
| $R_{\text{CO}_{2}}$, $C_{\text{lsl,a}}$, $C_{\text{lsln,a}}$, $C_{\text{met,a}}$, $C_{\text{bm,a}}$, $C_{\text{hs,a}}$, $C_{\text{hp,a}}$ | `rspc` (`hsc_d(j)%rsp_c`), `lslcta`, `lslncta`, `lmcta`, `bmcta`, `hscta`, `hpcta` | Soil $\text{CO}_{2}$ respiration and actual decomposed pool C fluxes ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$) |
| $\alpha_{1,\text{CO}_{2}}$, $\alpha_{\text{bm,CO}_{2}}$, $\alpha_{\text{hs,CO}_{2}}$, $\alpha_{\text{hp,CO}_{2}}$ | `org_allo(cf_lyr)%a1co2`, `%abco2`, `%asco2`, `%apco2` | [`r\_a1co2`](../../../introduction-1/carbon/carbon.bsn/r_a1co2.md), [`r\_abco2`](../../../introduction-1/carbon/carbon.bsn/r_abco2.md), [`r\_asco2`](../../../introduction-1/carbon/carbon.bsn/r_asco2.md), [`r\_apco2`](../../../introduction-1/carbon/carbon.bsn/r_apco2.md) |
| $C_{\text{tot}}$, $C_{\text{seq}}$ | `soil1(j)%tot(k)%c`, `soil1(j)%seq(k)%c` | Total and sequestered layer organic carbon stocks ($\text{kg C}\,\text{ha}^{-1}$) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Surface-layer microbial N:C ratio is overwritten:** In layer 1, [`cbn_zhang2.f90#L464-L477`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L464-L477) uses two separate `if` blocks, so the `else` of the second replaces `ncbm = .1` with `.05` whenever `rsdn_pct > 2.` (from source reading).
* **Slow humus phosphorus is never mineralized:** [`cbn_zhang2.f90#L732-L739`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L732-L739) bases the rate on nitrogen released by the slow and passive humus pools but takes phosphorus only from the passive pool (from source reading).
* **The reserved one-pool setting is accepted:** With `carbon = 1`, no residue decomposition or organic matter mineralization runs and no organic nitrogen leaves in runoff, because [`hru_control.f90#L388-L404`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L404) and [`hru_control.f90#L530-L537`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L530-L537) act only for `cswat` `0` or `2` (from source reading).

</details>

### Changes from SWAT 2009

* SWAT 2009 Equations 3:5.1.1a to 3:5.1.8 described the single-pool C-FARM formulation of Kemanian and Stöckle (2010). In current SWAT+, that one-pool option (`cswat = 1`) is reserved and unimplemented; active dynamic carbon simulations (`cswat = 2`) execute the five-pool CENTURY/SWAT-C equations documented above.

### Related literature

* Kemanian, A. R., and C. O. Stöckle. (2010). C-Farm: A simple model to estimate the carbon balance of soil profiles. *European Journal of Agronomy*, 32, 22–29.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5.1, Eqs. 3:5.1.1a–3:5.1.8, pp. 239–243. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=263)
* Parton, W. J., J. W. B. Stewart, and C. V. Cole. (1988). Dynamics of C, N, P and S in grassland soils: A model. *Biogeochemistry*, 5, 109–131.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
