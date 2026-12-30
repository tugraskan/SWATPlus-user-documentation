# Sub-model Description

In SWAT+, active dynamic soil carbon cycling simulates surface crop residue breakdown, partitioning of soil crop residues into litter fractions, and daily turnover of five interacting below-ground organic pools per soil layer: structural litter, metabolic litter, microbial biomass, slow humus, and passive humus. The formulation follows the SWAT-C implementation of the CENTURY approach (Zhang et al., 2013). Initialization of these carbon, nitrogen, and phosphorus pools is described in [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md).

### Surface residue decomposition and soil residue partitioning

Each day, above-ground surface residue undergoes solar photodegradation followed by microbial decomposition into the surface soil layer when layer temperature exceeds $0\,^\circ\text{C}$. Photodegradation removes a fixed daily fraction of above-ground residue mass, carbon, nitrogen, and phosphorus:

$$\Delta M_{\text{photo}} = f_{\text{photo}}\,M_{\text{abg}}$$

where:

* $\Delta M_{\text{photo}}$ is the surface residue lost daily to photodegradation ($\text{kg}\,\text{ha}^{-1}$),
* $f_{\text{photo}}$ is the daily photodegradation fraction (dimensionless), and
* $M_{\text{abg}}$ is the above-ground surface residue pool mass, carbon, nitrogen, or phosphorus ($\text{kg}\,\text{ha}^{-1}$).

When soil surface temperature exceeds $0\,^\circ\text{C}$, the remaining surface residue decomposes into the first soil layer at a rate controlled by a plant decomposition coefficient modified by residue C:N and C:P stoichiometry, soil water factor, and temperature factor (computed as in [Residue Decomposition and Mineralization](../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md)):

$$\delta_{\text{surf}} = r_{\text{pl}}\,\min\!\left(f_{\text{CN}},\,f_{\text{CP}},\,1\right)\,\sqrt{\gamma_{\text{tmp}}\,\gamma_{\text{sw}}}$$

where:

* $\delta_{\text{surf}}$ is the daily surface residue decomposition fraction transferred to the surface soil layer (dimensionless),
* $r_{\text{pl}}$ is the plant-specific optimum residue decomposition coefficient ($\text{d}^{-1}$),
* $f_{\text{CN}}$ and $f_{\text{CP}}$ are exponential nutrient-limitation factors computed from residue C:N and C:P ratios relative to reference values $\text{C:N}_{\text{ref}}$ and $\text{C:P}_{\text{ref}}$ (dimensionless), and
* $\gamma_{\text{tmp}}$ and $\gamma_{\text{sw}}$ are the layer-1 soil temperature and moisture factors (dimensionless).

Below-ground and tilled-in soil residues in layers warmer than $0\,^\circ\text{C}$ are partitioned completely each day into metabolic litter ($f_{\text{met}}$) and structural litter ($f_{\text{str}}$) fractions as a function of the residue lignin-to-nitrogen ratio $r_{\text{LN}}$, following the CENTURY partitioning rule (Parton et al., 1988):

$$r_{\text{LN}} = \frac{f_{\text{lig}}\,M_{\text{rsd}}}{N_{\text{rsd}}}$$

where:

* $r_{\text{LN}}$ is the lignin-to-nitrogen mass ratio of the decomposing residue origin (dimensionless),
* $f_{\text{lig}}$ is the above-ground or below-ground plant residue lignin fraction (dimensionless),
* $M_{\text{rsd}}$ is the dry mass of that soil residue pool ($\text{kg}\,\text{ha}^{-1}$), and
* $N_{\text{rsd}}$ is the nitrogen mass of that soil residue pool ($\text{kg N}\,\text{ha}^{-1}$).

$$f_{\text{met}} = 0.85 - 0.018\,r_{\text{LN}}, \qquad f_{\text{str}} = 1 - f_{\text{met}}$$

where:

* $f_{\text{met}}$ is the metabolic litter fraction receiving mass, carbon, nitrogen, and phosphorus (dimensionless), and
* $f_{\text{str}}$ is the structural litter fraction receiving mass, carbon, nitrogen, and phosphorus (dimensionless), with the lignin fraction $r_{\text{L}} = \min(f_{\text{lig}}, f_{\text{str}})$ tracked explicitly inside the structural pool.

### Environmental and tillage modifiers

Within each active soil layer ($T > 0\,^\circ\text{C}$ and water held above the wilting point), daily organic matter decay is scaled by four environmental modifiers: soil moisture ($\gamma_{\text{sw}}$), soil temperature ($\gamma_{\text{tmp}}$), oxygen availability with depth ($\gamma_{\text{ox}}$), and tillage acceleration ($\gamma_{\text{till}}$).

Two soil moisture options are supported. Under the standard SWAT moisture function, $\gamma_{\text{sw}}$ increases nonlinearly with soil water content; under the CENTURY moisture/aeration option, $\gamma_{\text{sw}} = w_{1}\,w_{2}$ combines a saturation-normalized water stress factor $w_{1}$ and a pore-space aeration factor $w_{2}$:

$$w_{1} = \left(1 + 4\left(1 - x_{1}\right)\right)x_{1}^{4}, \qquad w_{2} = 0.5 + \frac{0.5\,x_{2}}{x_{2} + \exp(-20\,x_{2})}$$

where:

* $w_{1}$ is the moisture control function (dimensionless),
* $w_{2}$ is the air-filled pore aeration factor (dimensionless),
* $x_{1}$ is the scaled soil water (dimensionless): it rises from $0$ to $0.4$ as water content goes from zero to the wilting point, from $0.4$ to $1$ between the wilting point and field capacity, and stays at $1$ above field capacity, and
* $x_{2}$ is the scaled air-filled porosity (dimensionless): $0.2\,v/0.1$ when the air-filled fraction $v$ is below $0.1$, and rising from $0.2$ toward $1$ as $v$ approaches the total porosity.

Three soil temperature modifier formulations are supported: the SWAT exponential function, the generalized cardinal beta temperature curve using minimum ($T_{n}$), optimum ($T_{\text{opt}}$), and maximum ($T_{x}$) temperatures, and the SWAT-N temperature equation:

$$\gamma_{\text{tmp}} = \begin{cases} \dfrac{T}{T + \exp(5.058 - 0.2504\,T)}, & \text{option 1, } T \le 35\,^\circ\text{C} \\[8pt] \dfrac{(T - T_{n})^{q}\,(T_{x} - T)}{(T_{\text{opt}} - T_{n})^{q}\,(T_{x} - T_{\text{opt}})}, & \text{option 2, } q = \dfrac{T_{n} - T_{\text{opt}}}{T_{\text{opt}} - T_{x}} \\[8pt] 0.9\,\dfrac{T}{T + \exp(9.93 - 0.312\,T)} + 0.1, & \text{option 3} \end{cases}$$

where:

* $\gamma_{\text{tmp}}$ is the soil temperature factor (dimensionless),
* $T$ is the soil layer temperature ($^\circ\text{C}$),
* $T_{n}$, $T_{\text{opt}}$, and $T_{x}$ are the cardinal minimum, optimum, and maximum microbial temperatures ($^\circ\text{C}$), and
* $q$ is the cardinal beta shape exponent (dimensionless).

For option 1 above $35\,^\circ\text{C}$, $\gamma_{\text{tmp}}$ declines linearly to zero at $60\,^\circ\text{C}$. Option 2 is zero at or below $T_{n}$ and at or above $T_{x}$.

Oxygen attenuation decreases biological activity with soil depth $z_{\text{mid}}$ ($\text{mm}$), tillage enhancement $\gamma_{\text{till}}$ scales activity after cultivation, and all factors combine multiplicatively:

$$\gamma_{\text{ox}} = 1 - \frac{0.8\,z_{\text{mid}}}{z_{\text{mid}} + \exp(18.40961 - 0.023683632\,z_{\text{mid}})}$$

where:

* $\gamma_{\text{ox}}$ is the depth oxygen availability factor (dimensionless), and
* $z_{\text{mid}}$ is the soil layer midpoint depth ($\text{mm}$).

$$c_{s} = 0.9\,\gamma_{\text{ox}}\,\gamma_{\text{till}}\,\sqrt{\gamma_{\text{tmp}}\,\gamma_{\text{sw}}}$$

where:

* $c_{s}$ is the combined daily environmental decay scalar (dimensionless),
* $\gamma_{\text{ox}}$ is the depth oxygen availability factor (dimensionless),
* $\gamma_{\text{till}}$ is the tillage acceleration factor (dimensionless; $1.6$ within tilled depth under DSSAT timing or $1 + f_{\text{till}}$ under cumulative tillage intensity),
* $\gamma_{\text{tmp}}$ is the soil temperature factor (dimensionless), and
* $\gamma_{\text{sw}}$ is the soil moisture factor (dimensionless).

When soil water conditions satisfy the denitrification threshold, nitrate denitrification is evaluated next as described in [Denitrification](../chapter-3-1-nitrogen/3-1.4-denitrification.md).

### Pool turnover, nitrogen coupling, and soil respiration

Potential daily carbon decomposition from structural litter ($C_{\text{str,p}}$), metabolic litter ($C_{\text{met,p}}$), microbial biomass ($C_{\text{bm,p}}$), slow humus ($C_{\text{hs,p}}$), and passive humus ($C_{\text{hp,p}}$) is proportional to pool size, base transformation rate, and $c_{s}$ (with structural decay further attenuated by lignin fraction $r_{\text{L}}$ and microbial turnover scaled by surface/sand texture factor $x_{\text{bm}}$):

$$C_{\text{str,p}} = k_{\text{str}}\,c_{s}\,\exp(-3\,r_{\text{L}})\,C_{\text{str}}, \qquad C_{\text{met,p}} = k_{\text{met}}\,c_{s}\,C_{\text{met}}$$

where:

* $C_{\text{str,p}}$ and $C_{\text{met,p}}$ are the potential daily carbon decomposition fluxes from structural and metabolic litter ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $k_{\text{str}}$ and $k_{\text{met}}$ are the optimum daily structural and metabolic transformation rate constants ($\text{d}^{-1}$),
* $c_{s}$ is the combined daily environmental decay scalar (dimensionless),
* $r_{\text{L}}$ is the structural lignin fraction (dimensionless), and
* $C_{\text{str}}$ and $C_{\text{met}}$ are the structural and metabolic litter carbon masses ($\text{kg C}\,\text{ha}^{-1}$).

$$C_{\text{bm,p}} = k_{\text{bm}}\,x_{\text{bm}}\,c_{s}\,C_{\text{bm}}, \qquad C_{\text{hs,p}} = k_{\text{hs}}\,c_{s}\,C_{\text{hs}}, \qquad C_{\text{hp,p}} = k_{\text{hp}}\,c_{s}\,C_{\text{hp}}$$

where:

* $C_{\text{bm,p}}$, $C_{\text{hs,p}}$, and $C_{\text{hp,p}}$ are the potential daily carbon decomposition fluxes from microbial biomass, slow humus, and passive humus ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $k_{\text{bm}}$, $k_{\text{hs}}$, and $k_{\text{hp}}$ are the optimum daily microbial, slow humus, and passive humus transformation rate constants ($\text{d}^{-1}$),
* $x_{\text{bm}}$ is the surface-versus-subsurface microbial texture multiplier (dimensionless),
* $c_{s}$ is the combined daily environmental decay scalar (dimensionless), and
* $C_{\text{bm}}$, $C_{\text{hs}}$, and $C_{\text{hp}}$ are the microbial, slow humus, and passive humus carbon masses ($\text{kg C}\,\text{ha}^{-1}$).

Potential N decay from each pool is calculated proportionally to its C:N ratio.

Each donor-to-receiver pool transformation imposes an N demand governed by the receiver C:N stoichiometry (microbial, slow, and passive N:C ratios). The N supply ($S_{\text{N}}$) is the available mineral N plus the N released by the transformations that have surplus. If total N demand ($D_{\text{N}}$) exceeds $S_{\text{N}}$, all N-limited transformations scale uniformly by $f_{\text{red}} = S_{\text{N}} / D_{\text{N}}$ (otherwise $f_{\text{red}} = 1$). Across each donor pool $A$ and receiver pool $B$, actual carbon transfer ($C_{A \rightarrow B}$) and associated $\text{CO}_{2}$ loss ($C_{\text{CO}_{2}, A}$) determine nitrogen flow ($N_{A \rightarrow B}$), mineralization ($M_{A \rightarrow B}$), or immobilization ($I_{A \rightarrow B}$):

$$N_{A \rightarrow B} = N_{A}\frac{C_{A \rightarrow B}}{C_{A}}, \qquad N_{\text{CO}_{2}, A} = N_{A}\frac{C_{\text{CO}_{2}, A}}{C_{A}}$$

where:

* $N_{A \rightarrow B}$ is the nitrogen transferred from donor pool $A$ to receiver pool $B$ ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $N_{\text{CO}_{2}, A}$ is the nitrogen released alongside carbon dioxide respiration ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $N_{A}$ and $C_{A}$ are the nitrogen and carbon masses in donor pool $A$ ($\text{kg}\,\text{ha}^{-1}$), and
* $C_{A \rightarrow B}$ and $C_{\text{CO}_{2}, A}$ are the actual transformed carbon and mineralized $\text{CO}_{2}$ carbon ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$).

$$I_{A \rightarrow B} = \max\!\left(0,\,\frac{C_{A \rightarrow B}}{\text{C:N}_{B}} - N_{A \rightarrow B}\right), \qquad M_{A \rightarrow B} = N_{\text{CO}_{2}, A} + \max\!\left(0,\,N_{A \rightarrow B} - \frac{C_{A \rightarrow B}}{\text{C:N}_{B}}\right)$$

where:

* $I_{A \rightarrow B}$ is the nitrogen immobilization flux ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $M_{A \rightarrow B}$ is the nitrogen mineralization flux ($\text{kg N}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $\text{C:N}_{B}$ is the target carbon-to-nitrogen ratio of receiving pool $B$ (dimensionless), and
* $C_{A \rightarrow B}$, $N_{A \rightarrow B}$, and $N_{\text{CO}_{2}, A}$ are as defined above ($\text{kg}\,\text{ha}^{-1}\,\text{d}^{-1}$).

Resulting net N mineralization/immobilization updates mineral $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$ as detailed in [Changes from previous version](changes-from-previous-version.md).

Daily soil $\text{CO}_{2}$ respiration ($R_{\text{CO}_{2}}$), total organic carbon ($C_{\text{tot}}$), and sequestered humic carbon ($C_{\text{seq}}$) per layer are summed across active flows and updated pools:

$$R_{\text{CO}_{2}} = 0.3\,C_{\text{lsl,a}} + \alpha_{1,\text{CO}_{2}}\left(C_{\text{lsln,a}} + C_{\text{met,a}}\right) + \alpha_{\text{bm,CO}_{2}}\,C_{\text{bm,a}} + \alpha_{\text{hs,CO}_{2}}\,C_{\text{hs,a}} + \alpha_{\text{hp,CO}_{2}}\,C_{\text{hp,a}}$$

where:

* $R_{\text{CO}_{2}}$ is the daily soil $\text{CO}_{2}$ carbon respiration ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$),
* $C_{\text{lsl,a}}$, $C_{\text{lsln,a}}$, $C_{\text{met,a}}$, $C_{\text{bm,a}}$, $C_{\text{hs,a}}$, and $C_{\text{hp,a}}$ are the actual daily decomposed carbon fluxes from lignin structural, non-lignin structural, metabolic, microbial, slow, and passive pools ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$), and
* $\alpha_{1,\text{CO}_{2}}$, $\alpha_{\text{bm,CO}_{2}}$, $\alpha_{\text{hs,CO}_{2}}$, and $\alpha_{\text{hp,CO}_{2}}$ are the respired carbon fractions of each pathway (dimensionless).

$$C_{\text{tot}} = C_{\text{str}} + C_{\text{met}} + C_{\text{bm}} + C_{\text{hs}} + C_{\text{hp}}, \qquad C_{\text{seq}} = C_{\text{bm}} + C_{\text{hs}} + C_{\text{hp}}$$

where:

* $C_{\text{tot}}$ is the total soil organic carbon in the layer ($\text{kg C}\,\text{ha}^{-1}$),
* $C_{\text{seq}}$ is the sequestered humic and microbial carbon in the layer ($\text{kg C}\,\text{ha}^{-1}$), and
* $C_{\text{str}}$, $C_{\text{met}}$, $C_{\text{bm}}$, $C_{\text{hs}}$, and $C_{\text{hp}}$ are the layer pool carbon masses ($\text{kg C}\,\text{ha}^{-1}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface residue photodegradation & decomposition | — | Active (`cswat == 2`). Daily photodegradation plus moisture/temp/C:N/C:P transfer to layer-1 `abg` soil residue (`Max(decr_min, decr)`, capped at `1.`, flushing below `1.e-10`). |
| Soil residue partitioning | — | Active (`cswat == 2`). Moves all layer soil residue (`decr = 1.0`) per origin into `meta`, `str`, and `lig` pools with `lmf` clamped to `[0.01, 0.7]`. |
| Environmental & tillage controls | — | Active (`cswat == 2`). Evaluates [`watf`](../../../introduction-1/carbon/carbon.bsn/watf.md) (`1` or `2`), [`tmpf`](../../../introduction-1/carbon/carbon.bsn/tmpf.md) (`1`, `2` via `fcgd`, or `3`), depth `ox`, [`idc\_till`](../../../introduction-1/basin-1/codes.bsn/idc_till.md) (`1` or `3`; `2` and `4` are empty stubs), and caps combined `cs` at `15.`. |
| 5-pool turnover, N scaling & `nut_np_flow` | — | Active (`cswat == 2`). Computes potential decay, `reduc = min(1., wmin / trnn)`, and pool-to-pool N fluxes and respiration via `nut_np_flow`. |
| Soil respiration & carbon totals | — | Active (`cswat == 2`). Accumulates `hsc_d%rsp_c` and updates `soil1(j)%tot(k)%c` and `soil1(j)%seq(k)%c`. |

The daily equations above are in `cbn_surfrsd_decomp`, `cbn_rsd_transfer`, `fcgd`, `nut_np_flow` and `cbn_zhang2`. Denitrification is described in [3:1.4](../chapter-3-1-nitrogen/3-1.4-denitrification.md), pool initialization in [3:1.1.1](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md), and runoff losses of organic carbon and nitrogen in [Organic N in Surface Runoff](../../section-4-erosion/nutrient-transport/organic-n-in-surface-runoff/README.md). The daily calling order, tillage counter, mineral nitrogen exchange, humus phosphorus mineralization and runoff calls are shown at the end of this section.

Photodegraded residue is subtracted from the surface residue but is not added to any emission or pool, so it leaves the carbon and nutrient balance ([`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L74-L76); a suspected model defect, from source reading).

Surface residue photodegradation and decomposition into soil layer 1 execute in [`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L74-L121):

[`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L74-L121)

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

[`cbn_rsd_transfer.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_rsd_transfer.f90#L99-L112)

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

[`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L341-L429)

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

[`fcgd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fcgd.f90#L21-L27)

```fortran
      if (xx <= tn .or. xx >= tx) then
        fcgd = 0.
        return
      end if
      qq = (tn - top)/(top - tx)
      fcgd = ((xx-tn)**qq)*(tx-xx)/(((top-tn)**qq)*(tx-top))
      if (fcgd < 0.) fcgd = 0.
```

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

Notice in layer `k == 1` ([`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L464-L477)), two separate `if` blocks set `org_ratio%ncbm`: the second `if (rsdn_pct > .01 .and. rsdn_pct <= 2.) ... else` unconditionally overwrites `ncbm = .1` with `.05` whenever `rsdn_pct > 2.` (a suspected model defect, from source reading).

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

#### Daily call order, tillage counter, and mineral nitrogen exchange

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

Humus phosphorus mineralization ([`cbn_zhang2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L732-L739)) calculates its rate from the nitrogen released by both the slow and passive humus pools, but takes phosphorus only from the passive pool. Phosphorus in the slow humus pool is therefore never mineralized (a suspected model defect, from source reading).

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
| $\Delta M_{\text{photo}}$, $f_{\text{photo}}$, $M_{\text{abg}}$ | `photo_decomp`, `photo_degrade_factor`, `pl_mass(j)%abg_rsd(ipl)` | Photodegradation loss using [`photo\_degrade\_factor`](../../../introduction-1/carbon/carbon.bsn/photo_degrade_factor.md) |
| $\delta_{\text{surf}}$, $r_{\text{pl}}$ | `decr`, `pldb(idp)%rsdco_pl` | Surface decay fraction using [`plnt\_decomp`](../../../introduction-1/databases/plants.plt/plnt_decomp.md) in `plants.plt` (floored at `decr_min`, capped at `1.`) |
| $f_{\text{CN}}$, $f_{\text{CP}}$, $\text{C:N}_{\text{ref}}$, $\text{C:P}_{\text{ref}}$ | `cnrf`, `cprf`, `cnr_ref`, `cpr_ref` | Nutrient limitation factors using [`cnr\_ref`](../../../introduction-1/carbon/carbon.bsn/cnr_ref.md), [`cnr\_cap`](../../../introduction-1/carbon/carbon.bsn/cnr_cap.md), [`cpr\_ref`](../../../introduction-1/carbon/carbon.bsn/cpr_ref.md), and [`cpr\_cap`](../../../introduction-1/carbon/carbon.bsn/cpr_cap.md) |
| $r_{\text{LN}}$, $f_{\text{lig}}$, $M_{\text{rsd}}$, $N_{\text{rsd}}$, $f_{\text{met}}$, $f_{\text{str}}$, $r_{\text{L}}$ | `rln`, `clg_o`, `t%m`, `t%n`, `lmf`, `lsf`, `rlr` | Residue origin partitioning in `cbn_rsd_transfer` (`lmf` clamped to `[0.01, 0.7]`) |
| $\gamma_{\text{sw}}$, $w_{1}$, $w_{2}$, $x_{1}$, $x_{2}$ | `org_con%sut`, `w1`, `w2`, `xx1`, `xx2` | Soil moisture factor (`watf = 1` or `2`) in `cbn_zhang2` |
| $\gamma_{\text{tmp}}$, $T$, $T_{n}$, $T_{\text{opt}}$, $T_{x}$, $q$ | `org_con%cdg`, `stemp`, `org_con%tn`, `%top`, `%tx`, `qq` | Soil temperature factor (`tmpf = 1`, `2` via `fcgd`, or `3`) using [`tn`](../../../introduction-1/carbon/carbon.bsn/tn.md), [`top`](../../../introduction-1/carbon/carbon.bsn/top.md), and [`tx`](../../../introduction-1/carbon/carbon.bsn/tx.md) |
| $\gamma_{\text{ox}}$, $z_{\text{mid}}$, $\gamma_{\text{till}}$, $c_{s}$ | `org_con%ox`, `mid_depth`, `org_con%till_eff`, `org_con%cs` | Depth oxygen, tillage, and combined environmental scalar (capped at `15.`) |
| $C_{\text{str,p}}$, $C_{\text{met,p}}$, $C_{\text{bm,p}}$, $C_{\text{hs,p}}$, $C_{\text{hp,p}}$ | `org_tran%lsctp`, `%lmctp`, `%bmctp`, `%hsctp`, `%hpctp` | Potential daily pool C turnover fluxes ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$) |
| $k_{\text{str}}$, $k_{\text{met}}$, $k_{\text{bm}}$, $k_{\text{hs}}$, $k_{\text{hp}}$, $x_{\text{bm}}$ | `carbdb(cf_lyr)%str_rate`, `%meta_rate`, `%microb_top_rate` / `%microb_rate`, `%hs_rate`, `%hp_rate`, `xbm` | [`r\_str\_rate`](../../../introduction-1/carbon/carbon.bsn/r_str_rate.md), [`r\_meta\_rate`](../../../introduction-1/carbon/carbon.bsn/r_meta_rate.md), [`r\_microb\_top\_rate`](../../../introduction-1/carbon/carbon.bsn/r_microb_top_rate.md), [`r\_microb\_rate`](../../../introduction-1/carbon/carbon.bsn/r_microb_rate.md), [`r\_hs\_rate`](../../../introduction-1/carbon/carbon.bsn/r_hs_rate.md), [`r\_hp\_rate`](../../../introduction-1/carbon/carbon.bsn/r_hp_rate.md) |
| $C_{\text{str}}$, $C_{\text{met}}$, $C_{\text{bm}}$, $C_{\text{hs}}$, $C_{\text{hp}}$ | `soil1(j)%str(k)%c`, `%meta(k)%c`, `%microb(k)%c`, `%hs(k)%c`, `%hp(k)%c` | Active soil organic pool carbon stocks ($\text{kg C}\,\text{ha}^{-1}$) |
| $N_{A \rightarrow B}$, $N_{\text{CO}_{2}, A}$, $N_{A}$, $C_{A}$, $C_{A \rightarrow B}$, $C_{\text{CO}_{2}, A}$, $I_{A \rightarrow B}$, $M_{A \rightarrow B}$, $\text{C:N}_{B}$ | `E_AtoB`, `EfromCO2`, `E_A`, `C_A`, `C_AtoB`, `CO2fromA`, `IMM_AtoB`, `MNR_AtoB`, `CEtoB` | Donor-to-receiver transformation stoichiometry in `nut_np_flow` |
| $R_{\text{CO}_{2}}$, $C_{\text{lsl,a}}$, $C_{\text{lsln,a}}$, $C_{\text{met,a}}$, $C_{\text{bm,a}}$, $C_{\text{hs,a}}$, $C_{\text{hp,a}}$ | `rspc` (`hsc_d(j)%rsp_c`), `lslcta`, `lslncta`, `lmcta`, `bmcta`, `hscta`, `hpcta` | Soil $\text{CO}_{2}$ respiration and actual decomposed pool C fluxes ($\text{kg C}\,\text{ha}^{-1}\,\text{d}^{-1}$) |
| $\alpha_{1,\text{CO}_{2}}$, $\alpha_{\text{bm,CO}_{2}}$, $\alpha_{\text{hs,CO}_{2}}$, $\alpha_{\text{hp,CO}_{2}}$ | `org_allo(cf_lyr)%a1co2`, `%abco2`, `%asco2`, `%apco2` | [`r\_a1co2`](../../../introduction-1/carbon/carbon.bsn/r_a1co2.md), [`r\_abco2`](../../../introduction-1/carbon/carbon.bsn/r_abco2.md), [`r\_asco2`](../../../introduction-1/carbon/carbon.bsn/r_asco2.md), [`r\_apco2`](../../../introduction-1/carbon/carbon.bsn/r_apco2.md) |
| $C_{\text{tot}}$, $C_{\text{seq}}$ | `soil1(j)%tot(k)%c`, `soil1(j)%seq(k)%c` | Total and sequestered layer organic carbon stocks ($\text{kg C}\,\text{ha}^{-1}$) |

### Changes from SWAT 2009

* SWAT 2009 Equations 3:5.1.1a to 3:5.1.8 described the single-pool C-FARM formulation of Kemanian and Stöckle (2010). In current SWAT+, that one-pool option (`cswat = 1`) is reserved and unimplemented; active dynamic carbon simulations (`cswat = 2`) execute the five-pool CENTURY/SWAT-C equations documented above.

### Related literature

* Kemanian, A. R., and C. O. Stöckle. (2010). C-Farm: A simple model to estimate the carbon balance of soil profiles. *European Journal of Agronomy*, 32, 22–29.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5.1, Eqs. 3:5.1.1a–3:5.1.8, pp. 239–243. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=263)
* Parton, W. J., J. W. B. Stewart, and C. V. Cole. (1988). Dynamics of C, N, P and S in grassland soils: A model. *Biogeochemistry*, 5, 109–131.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
