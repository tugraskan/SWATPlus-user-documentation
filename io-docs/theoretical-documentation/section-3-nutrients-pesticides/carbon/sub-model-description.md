# Sub-model Description

In SWAT+, active dynamic soil carbon cycling simulates surface crop residue breakdown, partitioning of soil crop residues into litter fractions, and daily turnover of five interacting below-ground organic pools per soil layer: structural litter, metabolic litter, microbial biomass, slow humus, and passive humus. Initialization of these carbon, nitrogen, and phosphorus pools is described in [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md).

### Surface residue decomposition and soil residue partitioning

Each day, above-ground surface residue undergoes solar photodegradation followed by microbial decomposition into the surface soil layer when layer temperature exceeds 0 °C. Photodegradation removes a fixed daily fraction of above-ground residue mass, carbon, nitrogen, and phosphorus:

$$\Delta M_{\text{photo}} = f_{\text{photo}}\,M_{\text{abg}}$$

where $\Delta M_{\text{photo}}$ is the surface residue lost daily to photodegradation ($\text{kg/ha}$), $f_{\text{photo}}$ is the daily photodegradation fraction (dimensionless), and $M_{\text{abg}}$ is the above-ground surface residue pool mass, carbon, nitrogen, or phosphorus ($\text{kg/ha}$).

When soil surface temperature exceeds 0 °C, the remaining surface residue decomposes into the first soil layer at a rate controlled by a plant decomposition coefficient modified by residue C:N and C:P stoichiometry, soil water factor, and temperature factor (computed as in [Residue Decomposition and Mineralization](../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md)):

$$\delta_{\text{surf}} = r_{\text{pl}}\,\min\!\left(f_{\text{CN}},\,f_{\text{CP}},\,1\right)\,\sqrt{\gamma_{\text{tmp}}\,\gamma_{\text{sw}}}$$

where:
* $\delta_{\text{surf}}$ is the daily surface residue decomposition fraction transferred to the surface soil layer (dimensionless),
* $r_{\text{pl}}$ is the plant-specific optimum residue decomposition coefficient ($\text{1/day}$),
* $f_{\text{CN}}$ and $f_{\text{CP}}$ are exponential nutrient-limitation factors computed from residue C:N and C:P ratios relative to reference values $\text{C:N}_{\text{ref}}$ and $\text{C:P}_{\text{ref}}$ (dimensionless),
* $\gamma_{\text{tmp}}$ and $\gamma_{\text{sw}}$ are the layer-1 soil temperature and moisture factors (dimensionless).

Below-ground and tilled-in soil residues in layers warmer than 0 °C are partitioned completely each day into metabolic litter ($f_{\text{met}}$) and structural litter ($f_{\text{str}}$) fractions as a function of the residue lignin-to-nitrogen ratio $r_{\text{LN}}$, following the CENTURY partitioning rule (Parton et al., 1988):

$$r_{\text{LN}} = \frac{f_{\text{lig}}\,M_{\text{rsd}}}{N_{\text{rsd}}}$$

$$f_{\text{met}} = 0.85 - 0.018\,r_{\text{LN}}, \qquad f_{\text{str}} = 1 - f_{\text{met}}$$

where:
* $r_{\text{LN}}$ is the lignin-to-nitrogen mass ratio of the decomposing residue origin (dimensionless),
* $f_{\text{lig}}$ is the above-ground or below-ground plant residue lignin fraction (dimensionless),
* $M_{\text{rsd}}$ and $N_{\text{rsd}}$ are the dry mass and nitrogen mass of that soil residue pool ($\text{kg/ha}$),
* $f_{\text{met}}$ and $f_{\text{str}}$ are the metabolic and structural litter fractions receiving mass, carbon, nitrogen, and phosphorus (dimensionless), with the lignin fraction $r_{\text{L}} = \min(f_{\text{lig}}, f_{\text{str}})$ tracked explicitly inside the structural pool.

### Environmental and tillage modifiers

Within each active soil layer ($T > 0\text{ °C}$ and soil water above wilting zero-storage), daily organic matter decay is scaled by four environmental modifiers: soil moisture ($\gamma_{\text{sw}}$), soil temperature ($\gamma_{\text{tmp}}$), oxygen availability with depth ($\gamma_{\text{ox}}$), and tillage acceleration ($\gamma_{\text{till}}$).

Two soil moisture options are supported. Under the standard SWAT moisture function, $\gamma_{\text{sw}}$ increases nonlinearly with soil water content; under the CENTURY moisture/aeration option, $\gamma_{\text{sw}} = w_1\,w_2$ combines a saturation-normalized water stress factor $w_1$ and a pore-space aeration factor $w_2$:

$$w_1 = \left(1 + 4\left(1 - x_1\right)\right)x_1^4, \qquad w_2 = 0.5 + \frac{0.5\,x_2}{x_2 + \exp(-20\,x_2)}$$

where $w_1$ is the moisture control function (dimensionless), $w_2$ is the air-filled pore aeration factor (dimensionless), $x_1$ is scaled soil water between wilting point and field capacity (dimensionless), and $x_2$ is scaled air-filled porosity (dimensionless).

Three soil temperature modifier formulations are supported: the SWAT exponential function, the generalized cardinal beta temperature curve using minimum ($T_n$), optimum ($T_{\text{opt}}$), and maximum ($T_x$) temperatures, and the SWAT-N temperature equation:

$$\gamma_{\text{tmp}} = \begin{cases} \dfrac{T}{T + \exp(5.058 - 0.2504\,T)}, & \text{option 1, } T \le 35\text{ °C} \\[8pt] \dfrac{(T - T_n)^q\,(T_x - T)}{(T_{\text{opt}} - T_n)^q\,(T_x - T_{\text{opt}})}, & \text{option 2, } q = \dfrac{T_n - T_{\text{opt}}}{T_{\text{opt}} - T_x} \\[8pt] 0.9\,\dfrac{T}{T + \exp(9.93 - 0.312\,T)} + 0.1, & \text{option 3} \end{cases}$$

where $\gamma_{\text{tmp}}$ is the soil temperature factor (dimensionless), $T$ is soil layer temperature ($\text{°C}$), and $T_n$, $T_{\text{opt}}$, and $T_x$ are cardinal minimum, optimum, and maximum microbial temperatures ($\text{°C}$). For option 1 above 35 °C, $\gamma_{\text{tmp}}$ declines linearly to zero at 60 °C.

Oxygen attenuation decreases biological activity with soil depth $z_{\text{mid}}$ (mm), tillage enhancement $\gamma_{\text{till}}$ scales activity after cultivation, and all factors combine multiplicatively:

$$\gamma_{\text{ox}} = 1 - \frac{0.8\,z_{\text{mid}}}{z_{\text{mid}} + \exp(18.40961 - 0.023683632\,z_{\text{mid}})}$$

$$c_s = 0.9\,\gamma_{\text{ox}}\,\gamma_{\text{till}}\,\sqrt{\gamma_{\text{tmp}}\,\gamma_{\text{sw}}}$$

where $\gamma_{\text{ox}}$ is the depth oxygen availability factor (dimensionless), $z_{\text{mid}}$ is layer midpoint depth ($\text{mm}$), $\gamma_{\text{till}}$ is the tillage acceleration factor (dimensionless; $1.6$ within tilled depth under DSSAT timing or $1 + f_{\text{till}}$ under cumulative tillage intensity), and $c_s$ is the combined daily environmental decay scalar (dimensionless). When soil water conditions satisfy the denitrification threshold, nitrate denitrification is evaluated next as described in [Denitrification](../chapter-3-1-nitrogen/3-1.4-denitrification.md).

### Pool turnover, nitrogen coupling, and soil respiration

Potential daily carbon decomposition from structural litter ($C_{\text{str,p}}$), metabolic litter ($C_{\text{met,p}}$), microbial biomass ($C_{\text{bm,p}}$), slow humus ($C_{\text{hs,p}}$), and passive humus ($C_{\text{hp,p}}$) is proportional to pool size, base transformation rate, and $c_s$ (with structural decay further attenuated by lignin fraction $r_{\text{L}}$ and microbial turnover scaled by surface/sand texture factor $x_{\text{bm}}$):

$$C_{\text{str,p}} = k_{\text{str}}\,c_s\,\exp(-3\,r_{\text{L}})\,C_{\text{str}}, \qquad C_{\text{met,p}} = k_{\text{met}}\,c_s\,C_{\text{met}}$$

$$C_{\text{bm,p}} = k_{\text{bm}}\,x_{\text{bm}}\,c_s\,C_{\text{bm}}, \qquad C_{\text{hs,p}} = k_{\text{hs}}\,c_s\,C_{\text{hs}}, \qquad C_{\text{hp,p}} = k_{\text{hp}}\,c_s\,C_{\text{hp}}$$

where $k_{\text{str}}$, $k_{\text{met}}$, $k_{\text{bm}}$, $k_{\text{hs}}$, and $k_{\text{hp}}$ are optimum daily transformation rate constants ($\text{1/day}$), $C_{\text{str}}$, $C_{\text{met}}$, $C_{\text{bm}}$, $C_{\text{hs}}$, and $C_{\text{hp}}$ are soil layer pool carbon masses ($\text{kg C/ha}$), $r_{\text{L}}$ is structural lignin fraction (dimensionless), and $x_{\text{bm}}$ is the surface-versus-subsurface microbial texture multiplier (dimensionless). Potential N decay from each pool is calculated proportionally to its C:N ratio.

Each donor-to-receiver pool transformation imposes an N demand governed by the receiver C:N stoichiometry (microbial, slow, and passive N:C ratios). If total N demand ($D_{\text{N}}$) exceeds available mineral N plus internal N surplus ($S_{\text{N}}$), all N-limited transformations scale uniformly by $f_{\text{red}} = S_{\text{N}} / D_{\text{N}}$ (otherwise $f_{\text{red}} = 1$). Across each donor pool $A$ and receiver pool $B$, actual carbon transfer ($C_{A \rightarrow B}$) and associated $\text{CO}_{2}$ loss ($C_{\text{CO}_{2}, A}$) determine nitrogen flow ($N_{A \rightarrow B}$), mineralization ($M_{A \rightarrow B}$), or immobilization ($I_{A \rightarrow B}$):

$$N_{A \rightarrow B} = N_A\frac{C_{A \rightarrow B}}{C_A}, \qquad N_{\text{CO}_2, A} = N_A\frac{C_{\text{CO}_2, A}}{C_A}$$

$$I_{A \rightarrow B} = \max\!\left(0,\,\frac{C_{A \rightarrow B}}{\text{C:N}_B} - N_{A \rightarrow B}\right), \qquad M_{A \rightarrow B} = N_{\text{CO}_2, A} + \max\!\left(0,\,N_{A \rightarrow B} - \frac{C_{A \rightarrow B}}{\text{C:N}_B}\right)$$

where:
* $C_A$ and $N_A$ are carbon and nitrogen masses in donor pool $A$ ($\text{kg/ha}$),
* $C_{A \rightarrow B}$ and $C_{\text{CO}_{2}, A}$ are actual transformed C and mineralized $\text{CO}_{2}$-C ($\text{kg C/ha/day}$),
* $\text{C:N}_{B}$ is the target carbon-to-nitrogen ratio of receiving pool $B$ (dimensionless),
* $I_{A \rightarrow B}$ and $M_{A \rightarrow B}$ are immobilization and mineralization N fluxes ($\text{kg N/ha/day}$). Resulting net N mineralization/immobilization updates mineral $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$ as detailed in [Changes from previous version](changes-from-previous-version.md).

Daily soil $\text{CO}_{2}$ respiration ($R_{\text{CO}_{2}}$, $\text{kg C/ha/day}$), total organic carbon ($C_{\text{tot}}$, $\text{kg C/ha}$), and sequestered humic carbon ($C_{\text{seq}}$, $\text{kg C/ha}$) per layer are summed across active flows and updated pools:

$$R_{\text{CO}_2} = 0.3\,C_{\text{lsl,a}} + \alpha_{1,\text{CO}_2}\left(C_{\text{lsln,a}} + C_{\text{met,a}}\right) + \alpha_{\text{bm,CO}_2}\,C_{\text{bm,a}} + \alpha_{\text{hs,CO}_2}\,C_{\text{hs,a}} + \alpha_{\text{hp,CO}_2}\,C_{\text{hp,a}}$$

$$C_{\text{tot}} = C_{\text{str}} + C_{\text{met}} + C_{\text{bm}} + C_{\text{hs}} + C_{\text{hp}}, \qquad C_{\text{seq}} = C_{\text{bm}} + C_{\text{hs}} + C_{\text{hp}}$$

where $C_{\text{lsl,a}}$, $C_{\text{lsln,a}}$, $C_{\text{met,a}}$, $C_{\text{bm,a}}$, $C_{\text{hs,a}}$, and $C_{\text{hp,a}}$ are actual daily decomposed C fluxes ($\text{kg C/ha/day}$) from lignin structural, non-lignin structural, metabolic, microbial, slow, and passive pools, and $\alpha_{\text{CO}_{2}}$ coefficients are the respired carbon fractions of each pathway (dimensionless).

### Source Code Implementation

**Classification: Active SWAT-C / CENTURY (`cswat == 2`).** This page owns the active daily equations in `cbn_surfrsd_decomp`, `cbn_rsd_transfer`, `fcgd`, `nut_np_flow`, and `cbn_zhang2` (environmental modifiers, 5-pool turnover, N limitation scaling, and $\text{CO}_{2}$/C totals). Denitrification is linked to [3:1.4](../chapter-3-1-nitrogen/3-1.4-denitrification.md); post-scaling ammonification/immobilization and humus P mineralization are owned by [Changes from previous version](changes-from-previous-version.md); pool initialization is owned by [3:1.1.1](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md); and runoff organic C/N losses are owned by [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md).

| Process / Component | Relationship to current SWAT+ code |
| --- | --- |
| Surface residue photodegradation & decomposition | Active (`cswat == 2`). Daily photodegradation plus moisture/temp/C:N/C:P transfer to layer-1 `abg` soil residue (`Max(decr_min, decr)`, capped at 1, flushing below `1.e-10`). |
| Soil residue partitioning | Active (`cswat == 2`). Moves all layer soil residue (`decr = 1.0`) per origin into `meta`, `str`, and `lig` pools with `lmf` clamped to `[0.01, 0.7]`. |
| Environmental & tillage controls | Active (`cswat == 2`). `watf` (`1` or `2`), `tmpf` (`1`, `2` via `fcgd`, or `3`), depth `ox`, `idc_till` (`1` or `3`; `2` and `4` are empty stubs), combined `cs` capped at `15.`. |
| 5-pool turnover, N scaling & `nut_np_flow` | Active (`cswat == 2`). Computes potential decay, `reduc = min(1, wmin / trnn)`, and pool-to-pool N fluxes and respiration via `nut_np_flow`. |
| Soil respiration & carbon totals | Active (`cswat == 2`). Accumulates `hsc_d%rsp_c` and updates `soil1%tot%c` and `soil1%seq%c`. |

Surface residue photodegradation and decomposition into soil layer 1 execute in [`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L74-L121):

```fortran
          photo_decomp = photo_degrade_factor * pl_mass(j)%abg_rsd(ipl)
          pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) - photo_decomp
          pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot - photo_decomp
          if (soil(j)%phys(1)%tmp > 0.) then
            !! compute soil water factor
            sut = .1 + .9 * Sqrt(soil(j)%phys(1)%st / soil(j)%phys(1)%fc)
            sut = Max(.05, sut)

            !!compute soil temperature factor
            xx = soil(j)%phys(1)%tmp
            cdg = .9 * xx / (xx + Exp(9.93 - .312 * xx)) + .1
            cdg = Max(.1, cdg)

            !! compute combined factor
            xx = cdg * sut
            if (xx < 0.) xx = 0.
            if (xx > 1.e6) xx = 1.e6
            csf = Sqrt(xx)

            !! compute residue decomp and mineralization of surface residue
            rmn1 = 0.
            rmp = 0.
            if (pl_mass(j)%abg_rsd(ipl)%n > 1.e-4) then
              cnr = pl_mass(j)%abg_rsd(ipl)%c / pl_mass(j)%abg_rsd(ipl)%n
              if (cnr > cnr_cap) cnr = cnr_cap
              cnrf = Exp(-.693 * (cnr - cnr_ref) / cnr_ref)
            else
              cnrf = 1.
            end if

            if (pl_mass(j)%abg_rsd(ipl)%p > 1.e-4) then
              cpr = pl_mass(j)%abg_rsd(ipl)%c / pl_mass(j)%abg_rsd(ipl)%p
              if (cpr > cpr_cap) cpr = cpr_cap
              cprf = Exp(-.693 * (cpr - cpr_ref) / cpr_ref)
            else
              cprf = 1.
            end if

            ca = Min(cnrf, cprf, 1.)

            idp = pcom(j)%plcur(ipl)%idplt
            decr = pldb(idp)%rsdco_pl * ca * csf
            decr = Max(bsn_prm%decr_min, decr)
            decr = Min(decr, 1.)
            decomp = decr * pl_mass(j)%abg_rsd(ipl)
            pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) - decomp
            pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot - decomp
            soil1(j)%pl(ipl)%rsd(1)%abg = soil1(j)%pl(ipl)%rsd(1)%abg + decomp
```

Soil residue origins (above- and below-ground) are partitioned into metabolic, structural, and structural lignin pools in [`cbn_rsd_transfer.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_rsd_transfer.f90#L99-L112):

```fortran
      subroutine partition_rsd (t, clg_o)
        type (organic_mass), intent (in) :: t     ! one origin's residue (abg or blg)
        real, intent (in) :: clg_o                ! that origin's lignin fraction
        rln = clg_o * t%m / (t%n + 1.e-5)                       ! lignin mass / N mass
        lmf = 0.85 - 0.018 * rln
        lmf = max(0.01, min(0.7, lmf))
        lsf = 1.0 - lmf
        rlr = min(0.8, clg_o)                                   ! lignin fraction (capped)
        rlr = min(rlr, lsf)                                     ! lignin <= structural (nonlig >= 0)
        soil1(j)%meta(k) = soil1(j)%meta(k) + lmf * t
        soil1(j)%str(k)  = soil1(j)%str(k)  + lsf * t           ! str%c reconstituted in cbn_zhang2; feeds str%m/%n/%p
        soil1(j)%lig(k)  = soil1(j)%lig(k)  + rlr * t           ! all residue lignin -> structural lignin
        soil1(j)%nonlig(k)%c = soil1(j)%nonlig(k)%c + (lsf - rlr) * t%c
      end subroutine partition_rsd
```

Soil water, tillage, temperature, oxygen, and combined environmental modifiers are computed per active soil layer in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L341-L429):

```fortran
          if (org_con%watf == 1) then
            if (wc - soil(j)%phys(k)%wpmm < 0.) then
              org_con%sut = .1 * (soil(j)%phys(k)%st /soil(j)%phys(k)%wpmm) ** 2
            else
              org_con%sut = .1 + .9 * sqrt(soil(j)%phys(k)%st / soil(j)%phys(k)%fc)
            end if
            org_con%sut = min(1., org_con%sut)
            org_con%sut = max(.05, org_con%sut)
          endif

          if (org_con%watf == 2) then
            svoid = soil(j)%phys(k)%por * (1.0 - (wc / (soil(j)%phys(k)%ul + soil(j)%phys(k)%wpmm)))
            if (wc <= soil(j)%phys(k)%wpmm) then
              xx1 = 0.4 * (wc / soil(j)%phys(k)%wpmm)
            elseif (wc <= fc) then
              xx1 = 0.4 + 0.6 * ((wc - soil(j)%phys(k)%wpmm)/(fc - soil(j)%phys(k)%wpmm))
            else
              xx1 = 1.0
            endif
            if (svoid >= 0.1) then
              xx2 = 0.2 + 0.8 * ((svoid - 0.1)/(soil(j)%phys(k)%por - .1))
            else
              xx2 = 0.2 * (svoid/0.1)
            endif
            w1 = (1.0 + 4.0 * (1.0 - xx1)) * xx1**4
            w2 = 0.5 + 0.5 * (xx2/(xx2 + exp(-20 * xx2)))
            org_con%sut = w1 * w2
          endif


          !compute tillage factor (till_eff) from armen
          org_con%till_eff = 1.0

          select case (bsn_cc%idc_till)

            case(1)
              !calculate tillage factor using dssat
              if (tillage_switch(j) .eq. 1 .and. tillage_days(j) .le. till_eff_days) then
                if (k == 1) then
                  org_con%till_eff = 1.6
                else
                  if (soil(j)%phys(k)%d .le. tillage_depth(j)) then
                    org_con%till_eff = 1.6
                  else if (soil(j)%phys(k-1)%d .lt. tillage_depth(j)) then
                    org_con%till_eff = 1.0 + 0.6 * (tillage_depth(j) - soil(j)%phys(k-1)%d) / (soil(j)%phys(k)%d - soil(j)%phys(k-1)%d)
                  end if
                end if
              else
                org_con%till_eff = 1.0
              end if

            case(2)
              ! place holder for epic method to compute till_eff

            case(3)
              ! This case uses the tillagf factor developed by Armen 16 January 2008 and is determined
              ! in the subroutine mgt_tillagef subroutine prior to running this subroutine.
              org_con%till_eff = 1. + soil(j)%ly(k)%tillagef

            case(4)
              ! place holder for dndc method

          end select

          !!compute soil temperature factor - when sol_tep is larger than 35, cdg is negative?
          if (org_con%tmpf == 1) then
            if(stemp <= 35.) then
              org_con%cdg = stemp /(stemp + exp(5.058 - .2504*stemp))
            elseif (soil(j)%phys(k)%tmp <= 60.) then
              org_con%cdg = 1.0 - 0.04*(stemp - 35.)
            else
              org_con%cdg = 0.0
            endif
          endif

          if (org_con%tmpf == 2) then
            org_con%cdg = fcgd(stemp)
          endif

          if (org_con%tmpf == 3) then
            org_con%cdg = 0.9 * (stemp/(stemp + exp(9.93 - 0.312 * stemp))) + 0.1
          endif

          mid_depth = (soil(j)%phys(kk)%d + soil(j)%phys(kk-1)%d)  / 2.0

          org_con%ox = 1. - 0.8 * mid_depth / (mid_depth + exp(18.40961 - 0.023683632 * mid_depth))

          !! compute combined factor
          org_con%cs = min(15., sqrt(org_con%cdg * org_con%sut) * 0.9* org_con%ox * org_con%till_eff)
```

Notice two implementation details in the block above (from source reading): `idc_till` values `2` and `4` are empty placeholders leaving `org_con%till_eff = 1.0`, and layer `k == 1` sets `kk = 2` at [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L318-L320) so `mid_depth` uses layer 2 rather than layer 1 midpoint depth.

Temperature option 2 evaluates the cardinal beta function in [`fcgd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fcgd.f90#L21-L27):

```fortran
      if (xx <= tn .or. xx >= tx) then
        fcgd = 0.
        return
      end if
      qq = (tn - top)/(top - tx)
      fcgd = ((xx-tn)**qq)*(tx-xx)/(((top-tn)**qq)*(tx-top))
      if (fcgd < 0.) fcgd = 0.
```

Potential carbon and nitrogen turnover rates for all five pools and N-limitation scaling `reduc` execute in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L500-L530):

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

Notice in layer `k == 1` ([`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L464-L477)), two separate `if` blocks set `org_ratio%ncbm`: the second `if (rsdn_pct > .01 .and. rsdn_pct <= 2.) ... else` unconditionally overwrites `ncbm = .1` with `.05` whenever `rsdn_pct > 2.` (source reading).

Nitrogen supply-versus-demand scaling `reduc` is evaluated in [`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L595-L600):

```fortran
              reduc = 1.
        !     reduce demand if supply limits

              if (wmin < trnn) then
                  reduc = wmin / trnn
              end if
```

Each donor-to-receiver nitrogen transfer, immobilization demand, and mineralization flux is computed by [`nut_np_flow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_np_flow.f90#L27-L60) (called in `cbn_zhang2` exclusively for nitrogen; residue and humus P updates are handled separately):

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_{\text{photo}}$ | `photo_degrade_factor` | [photo\_degrade\_factor](../../../introduction-1/carbon/carbon.bsn/photo_degrade_factor.md) |
| $\text{C:N}_{\text{ref}}$, C:N cap | `cnr_ref`, `cnr_cap` | [cnr\_ref](../../../introduction-1/carbon/carbon.bsn/cnr_ref.md), [cnr\_cap](../../../introduction-1/carbon/carbon.bsn/cnr_cap.md) |
| $\text{C:P}_{\text{ref}}$, C:P cap | `cpr_ref`, `cpr_cap` | [cpr\_ref](../../../introduction-1/carbon/carbon.bsn/cpr_ref.md), [cpr\_cap](../../../introduction-1/carbon/carbon.bsn/cpr_cap.md) |
| $r_{\text{pl}}$ | `pldb(idp)%rsdco_pl` | [plnt\_decomp](../../../introduction-1/databases/plants.plt/plnt_decomp.md) in `plants.plt` |
| Moisture / temp option switches | `org_con%watf`, `org_con%tmpf` | [watf](../../../introduction-1/carbon/carbon.bsn/watf.md), [tmpf](../../../introduction-1/carbon/carbon.bsn/tmpf.md) |
| $T_n$, $T_{\text{opt}}$, $T_x$ (°C) | `org_con%tn`, `org_con%top`, `org_con%tx` | [tn](../../../introduction-1/carbon/carbon.bsn/tn.md), [top](../../../introduction-1/carbon/carbon.bsn/top.md), [tx](../../../introduction-1/carbon/carbon.bsn/tx.md) |
| Tillage method selector | `bsn_cc%idc_till` | [idc\_till](../../../introduction-1/basin-1/codes.bsn/idc_till.md) (`1` = DSSAT, `3` = tillagef) |
| $k_{\text{str}}$, $k_{\text{met}}$, $k_{\text{bm}}$, $k_{\text{hs}}$, $k_{\text{hp}}$ | `carbdb(cf_lyr)%str_rate`, `%meta_rate`, `%microb_top_rate` / `%microb_rate`, `%hs_rate`, `%hp_rate` | [r\_str\_rate](../../../introduction-1/carbon/carbon.bsn/r_str_rate.md), [r\_meta\_rate](../../../introduction-1/carbon/carbon.bsn/r_meta_rate.md), [r\_microb\_top\_rate](../../../introduction-1/carbon/carbon.bsn/r_microb_top_rate.md), [r\_microb\_rate](../../../introduction-1/carbon/carbon.bsn/r_microb_rate.md), [r\_hs\_rate](../../../introduction-1/carbon/carbon.bsn/r_hs_rate.md), [r\_hp\_rate](../../../introduction-1/carbon/carbon.bsn/r_hp_rate.md) |
| $\alpha_{\text{CO}_{2}}$ respiration fractions | `org_allo(cf_lyr)%a1co2`, `%abco2`, `%asco2`, `%apco2` | [r\_a1co2](../../../introduction-1/carbon/carbon.bsn/r_a1co2.md), [r\_abco2](../../../introduction-1/carbon/carbon.bsn/r_abco2.md), [r\_asco2](../../../introduction-1/carbon/carbon.bsn/r_asco2.md), [r\_apco2](../../../introduction-1/carbon/carbon.bsn/r_apco2.md) |
| $R_{\text{CO}_{2}}$, $C_{\text{tot}}$, $C_{\text{seq}}$ | `hsc_d(j)%rsp_c`, `soil1(j)%tot(k)%c`, `soil1(j)%seq(k)%c` | Calculated daily per HRU soil layer |

### Related literature

Parton et al. (1988) introduced the five-pool CENTURY SOM framework, and Zhang et al. (2013) ported its daily carbon, nitrogen, and tillage-coupled turnover into SWAT-C, which forms the active SWAT+ carbon model. Historical single-pool C-FARM concepts derive from Kemanian and Stockle (2010), Hassink and Whitmore (1997), and Six et al. (2002).

### Changes from SWAT 2009

SWAT 2009 Equations 3:5.1.1a to 3:5.1.8 described the single-pool C-FARM formulation of Kemanian and Stockle (2010). In current SWAT+, that one-pool option (`cswat = 1`) is reserved and unimplemented; active dynamic carbon simulations (`cswat = 2`) execute the five-pool CENTURY/SWAT-C equations documented above.
