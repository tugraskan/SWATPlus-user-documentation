# Residue Decomposition and Partitioning

This page covers the first daily step of the five-pool carbon model (Zhang et al., 2013): the breakdown of surface residue and the division of soil residue into litter pools. The pools it feeds are described on [Sub-model Description](sub-model-description.md).

Each day, above-ground surface residue undergoes solar photodegradation followed by microbial decomposition into the surface soil layer when layer temperature exceeds $0\,^\circ\text{C}$. Photodegradation removes a fixed daily fraction of above-ground residue mass, carbon, nitrogen, and phosphorus:

$$\Delta M_{\text{photo}} = f_{\text{photo}}\,M_{\text{abg}} \qquad \text{3:5.1.7}$$

where:

* $\Delta M_{\text{photo}}$ is the surface residue lost daily to photodegradation ($\text{kg}\,\text{ha}^{-1}$),
* $f_{\text{photo}}$ is the daily photodegradation fraction (dimensionless), and
* $M_{\text{abg}}$ is the above-ground surface residue pool mass, carbon, nitrogen, or phosphorus ($\text{kg}\,\text{ha}^{-1}$).

When soil surface temperature exceeds $0\,^\circ\text{C}$, the remaining surface residue decomposes into the first soil layer at a rate controlled by a plant decomposition coefficient modified by residue C:N and C:P stoichiometry, soil water factor, and temperature factor (computed as in [Residue Decomposition and Mineralization](../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md)):

$$\delta_{\text{surf}} = r_{\text{pl}}\,\min\!\left(f_{\text{CN}},\,f_{\text{CP}},\,1\right)\,\sqrt{\gamma_{\text{tmp}}\,\gamma_{\text{sw}}} \qquad \text{3:5.1.8}$$

where:

* $\delta_{\text{surf}}$ is the daily surface residue decomposition fraction transferred to the surface soil layer (dimensionless),
* $r_{\text{pl}}$ is the plant-specific optimum residue decomposition coefficient ($\text{d}^{-1}$),
* $f_{\text{CN}}$ and $f_{\text{CP}}$ are exponential nutrient-limitation factors computed from residue C:N and C:P ratios relative to reference values $\text{C:N}_{\text{ref}}$ and $\text{C:P}_{\text{ref}}$ (dimensionless), and
* $\gamma_{\text{tmp}}$ and $\gamma_{\text{sw}}$ are the layer-1 soil temperature and moisture factors (dimensionless).

Below-ground and tilled-in soil residues in layers warmer than $0\,^\circ\text{C}$ are partitioned completely each day into metabolic litter ($f_{\text{met}}$) and structural litter ($f_{\text{str}}$) fractions as a function of the residue lignin-to-nitrogen ratio $r_{\text{LN}}$, following the CENTURY partitioning rule (Parton et al., 1988):

$$r_{\text{LN}} = \frac{f_{\text{lig}}\,M_{\text{rsd}}}{N_{\text{rsd}}} \qquad \text{3:5.1.9}$$

where:

* $r_{\text{LN}}$ is the lignin-to-nitrogen mass ratio of the decomposing residue origin (dimensionless),
* $f_{\text{lig}}$ is the above-ground or below-ground plant residue lignin fraction (dimensionless),
* $M_{\text{rsd}}$ is the dry mass of that soil residue pool ($\text{kg}\,\text{ha}^{-1}$), and
* $N_{\text{rsd}}$ is the nitrogen mass of that soil residue pool ($\text{kg N}\,\text{ha}^{-1}$).

$$f_{\text{met}} = 0.85 - 0.018\,r_{\text{LN}}, \qquad f_{\text{str}} = 1 - f_{\text{met}} \qquad \text{3:5.1.10}$$

where:

* $f_{\text{met}}$ is the metabolic litter fraction receiving mass, carbon, nitrogen, and phosphorus (dimensionless), and
* $f_{\text{str}}$ is the structural litter fraction receiving mass, carbon, nitrogen, and phosphorus (dimensionless), with the lignin fraction $r_{\text{L}} = \min(f_{\text{lig}}, f_{\text{str}})$ tracked explicitly inside the structural pool.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface residue photodegradation & decomposition | 3:5.1.7, 3:5.1.8 | Active (`cswat == 2`). Daily photodegradation plus moisture/temp/C:N/C:P transfer to layer-1 `abg` soil residue (`Max(decr_min, decr)`, capped at `1.`, flushing below `1.e-10`); see known implementation issues below. |
| Soil residue partitioning | 3:5.1.9, 3:5.1.10 | Active (`cswat == 2`). Moves all layer soil residue (`decr = 1.0`) per origin into `meta`, `str`, and `lig` pools with `lmf` clamped to `[0.01, 0.7]`. |

The equations above are in `cbn_surfrsd_decomp` and `cbn_rsd_transfer`.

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta M_{\text{photo}}$, $f_{\text{photo}}$, $M_{\text{abg}}$ | `photo_decomp`, `photo_degrade_factor`, `pl_mass(j)%abg_rsd(ipl)` | Photodegradation loss using [`photo\_degrade\_factor`](../../../introduction-1/carbon/carbon.bsn/photo_degrade_factor.md) |
| $\delta_{\text{surf}}$, $r_{\text{pl}}$ | `decr`, `pldb(idp)%rsdco_pl` | Surface decay fraction using [`plnt\_decomp`](../../../introduction-1/databases/plants.plt/plnt_decomp.md) in `plants.plt` (floored at `decr_min`, capped at `1.`) |
| $f_{\text{CN}}$, $f_{\text{CP}}$, $\text{C:N}_{\text{ref}}$, $\text{C:P}_{\text{ref}}$ | `cnrf`, `cprf`, `cnr_ref`, `cpr_ref` | Nutrient limitation factors using [`cnr\_ref`](../../../introduction-1/carbon/carbon.bsn/cnr_ref.md), [`cnr\_cap`](../../../introduction-1/carbon/carbon.bsn/cnr_cap.md), [`cpr\_ref`](../../../introduction-1/carbon/carbon.bsn/cpr_ref.md), and [`cpr\_cap`](../../../introduction-1/carbon/carbon.bsn/cpr_cap.md) |
| $r_{\text{LN}}$, $f_{\text{lig}}$, $M_{\text{rsd}}$, $N_{\text{rsd}}$, $f_{\text{met}}$, $f_{\text{str}}$, $r_{\text{L}}$ | `rln`, `clg_o`, `t%m`, `t%n`, `lmf`, `lsf`, `rlr` | Residue origin partitioning in `cbn_rsd_transfer` (`lmf` clamped to `[0.01, 0.7]`) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Photodegraded residue leaves the mass balance:** [`cbn_surfrsd_decomp.f90#L74-L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L74-L76) subtracts the photodegraded mass from surface residue without adding it to any emission or pool, so its carbon and nutrients disappear (from source reading).

</details>

### Changes from SWAT 2009

* SWAT 2009 decayed residue and manure pools with first-order kinetics (SWAT 2009 Eqs. 3:5.1.1a–3:5.1.1b). The five-pool model instead moves surface residue into the soil and divides soil residue into metabolic and structural litter.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5.1, Eqs. 3:5.1.1a–3:5.1.1c, pp. 239–240. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=263)
* Parton, W. J., J. W. B. Stewart, and C. V. Cole. (1988). Dynamics of C, N, P and S in grassland soils: A model. *Biogeochemistry*, 5, 109–131.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
