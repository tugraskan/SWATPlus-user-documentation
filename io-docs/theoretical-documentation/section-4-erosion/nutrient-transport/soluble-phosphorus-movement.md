# Soluble Phosphorus Movement

The primary mechanism of phosphorus movement in the soil is diffusion, the migration of ions over small distances (1–2 mm) in the soil solution in response to a concentration gradient. Due to the low mobility of solution phosphorus, surface runoff only partially interacts with the soluble phosphorus stored in the surface soil layer. SWAT+ models both surface runoff extraction and subsurface percolation and tile-drainage leaching of labile phosphorus.

### Surface Runoff Extraction

The mass of soluble phosphorus transported in surface runoff depends on the labile phosphorus pool in the surface soil layer, surface runoff depth, and the phosphorus soil partitioning coefficient (the ratio of soluble phosphorus concentration in the surface layer to the concentration in surface runoff):

$$P_{\text{surf}} = \frac{P_{\text{lab},1}\,Q_{\text{surf}}}{\rho_{b,1}\,d_{1}\,k_{d,\text{surf}} + 1} \qquad \text{4:2.3.1}$$

where:

* $P_{\text{surf}}$ is the soluble phosphorus lost in surface runoff (kg P/ha),
* $P_{\text{lab},1}$ is the amount of labile phosphorus in soil layer 1 after adding surface run-on (kg P/ha),
* $Q_{\text{surf}}$ is the daily surface runoff depth (mm H2O),
* $\rho_{b,1}$ is the bulk density of soil layer 1 ($\text{Mg/m}^{3}$),
* $d_{1}$ is the thickness of soil layer 1 (mm), and
* $k_{d,\text{surf}}$ is the phosphorus soil partitioning coefficient ($\text{m}^{3}\text{/Mg}$).

Calculated surface runoff loss is bounded between $0$ and $P_{\text{lab},1}$ and subtracted from the layer-1 labile phosphorus pool.

### Subsurface Percolation and Tile Leaching

For each soil layer $ly$ (excluding septic layers), SWAT+ calculates soluble phosphorus leached with percolating water using an exponential extraction function:

$$P_{\text{lch},ly} = 0.001\,P_{\text{lab},ly}\left[1 - \exp\!\left(\frac{-w_{\text{perc},ly}}{0.01\,ST_{ly} + 0.1\,\rho_{b,ly}\,k_{p,\text{perc}}}\right)\right] \qquad \text{4:2.3.2}$$

where:

* $P_{\text{lch},ly}$ is the soluble phosphorus leached from layer $ly$ (kg P/ha),
* $P_{\text{lab},ly}$ is the labile phosphorus in layer $ly$ (kg P/ha),
* $w_{\text{perc},ly}$ is the percolation out of layer $ly$ (mm H2O),
* $ST_{ly}$ is the drainable water stored above wilting point in layer $ly$ (mm H2O),
* $\rho_{b,ly}$ is the bulk density of layer $ly$ ($\text{Mg/m}^{3}$), and
* $k_{p,\text{perc}}$ is the phosphorus percolation coefficient ($10\text{ m}^{3}\text{/Mg}$).

Leached phosphorus is capped at $P_{\text{lab},ly}$, added to layer $ly + 1$ for intermediate layers, and recorded as bottom-layer profile leaching. If the layer contains subsurface tile drainage, SWAT+ evaluates the same equation with tile drainage flow $Q_{\text{tile}}$ (mm H2O) replacing $w_{\text{perc},ly}$, and records the resulting tile-drainage soluble phosphorus loss.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface runoff soluble P | 4:2.3.1 | Modified ([`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L63-L72)). Adds `+ 1.` to the partitioning denominator, uses `phys(1)%d`, and includes surface run-on `ht1%solp`. |
| Percolation and tile P leaching | 4:2.3.2 | New in SWAT+ ([`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L75-L105)). Evaluates exponential extraction per layer (skipping `i_sep(j)`) for `prk` and `qtile` (`ldrain`). |

In [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L51-L56), when groundwater solute exchange is active, aquifer-to-soil phosphorus mass is first added to each layer's labile pool (from source reading, the upstream aquifer transfer routine leaves its local solute-mass array at zero, so `hru_soil(j,jj,2)` adds zero phosphorus even when `gw_soil_flag == 1` and `gw_solute_flag == 1`):

[`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L51-L56)

```fortran
      if(gw_soil_flag.eq.1 .and. gw_solute_flag == 1) then
        do jj = 1,soil(j)%nly
          soil1(j)%mp(jj)%lab = soil1(j)%mp(jj)%lab + hru_soil(j,jj,2) !kg/ha
          gwsoilp(j) = gwsoilp(j) + hru_soil(j,jj,2) !HRU total
        enddo
      endif
```

Next, incoming surface run-on (`ht1%solp`) is added to layer 1 and surface runoff soluble P loss (`surqsolp`, Equation 4:2.3.1) is computed in [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L63-L72) (where `phys(1)%d` is the `10.` mm layer created by [`soils_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L96) when the input first layer exceeds `19.5` mm):

[`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L63-L72)

```fortran
      soil1(j)%mp(1)%lab = soil1(j)%mp(1)%lab + ht1%solp !HAK/KDW

      !! compute soluble P lost in surface runoff
      xx = soil(j)%phys(1)%bd * soil(j)%phys(1)%d * hru(j)%nut%phoskd
      surqsolp(j) = soil1(j)%mp(1)%lab  * surfq(j) / (xx + 1.)   !dont merge
      !!units ==> surqsolp = [kg/ha * mm] / [t/m^3 * mm * m^3/t] = kg/ha
      surqsolp(j) = Min(surqsolp(j), soil1(j)%mp(1)%lab)
      surqsolp(j) = Max(surqsolp(j), 0.)
      hls_d(j)%surqsolp = surqsolp(j)
      soil1(j)%mp(1)%lab = soil1(j)%mp(1)%lab - surqsolp(j)
```

Soil profile percolation and tile-drainage soluble P leaching are computed in [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L75-L105):

[`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L75-L105)

```fortran
      do ly = 1, soil(j)%nly
        vap = 0.
       if (ly /= i_sep(j)) then
         vap = -soil(j)%ly(ly)%prk / (.01 * soil(j)%phys(ly)%st + .1 * hru(j)%nut%pperco *  soil(j)%phys(ly)%bd)
         if (soil1(j)%mp(ly)%lab < 1.e-10) then
           soil1(j)%mp(ly)%lab = 0.0  ! to prevent gfortran runtime error.
         endif
         plch = .001 * soil1(j)%mp(ly)%lab * (1. - exp_w(vap))
         plch = Min(plch, soil1(j)%mp(ly)%lab)
         soil1(j)%mp(ly)%lab = soil1(j)%mp(ly)%lab - plch
         if (ly == soil(j)%nly) then
           !! leach p from bottom layer
           hls_d(j)%lchlabp = plch
         else
           !! perc p to next layer
           soil1(j)%mp(ly+1)%lab = soil1(j)%mp(ly+1)%lab + plch
         endif
         !! tile p
         if (ly == hru(j)%lumv%ldrain) then
           vap = -qtile / (.01 * soil(j)%phys(ly)%st + .1 * hru(j)%nut%pperco *  soil(j)%phys(ly)%bd)
           plch = .001 * soil1(j)%mp(ly)%lab * (1. - exp_w(vap))
           plch = Min(plch, soil1(j)%mp(ly)%lab)
           soil1(j)%mp(ly)%lab = soil1(j)%mp(ly)%lab - plch
           hls_d(j)%tilelabp = plch
         endif
        endif
        !rtb gwflow: store phosphorus leaching concentration for gwflow module
        if(bsn_cc%gwflow == 1 .and. gw_solute_flag == 1) then
          gwflow_percsol(j,2) = hls_d(j)%lchlabp
        endif
      end do
```

From source reading: calibrating basin-level `pperco` ([`cal_parm_select.f90#L412-L414`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L412-L414)) or `phoskd` ([`cal_parm_select.f90#L416-L418`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L416-L418)) updates `bsn_prm` after [`hrudb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L30-L31) has already copied those values into `hru(:)%nut`; `if (ly /= i_sep(j))` skips both percolation and tile P leaching when a layer matches `i_sep(j)` (including `ldrain` if coincident); and line 103 copies `hls_d(j)%lchlabp` (kg P/ha) into `gwflow_percsol(j,2)` despite the comment labeling it a concentration.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{surf}}$ | `surqsolp(j)` (`hls_d(j)%surqsolp`) | Calculated daily in [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L67-L71) (kg P/ha) |
| $P_{\text{lab},1}$, $P_{\text{lab},ly}$ | `soil1(j)%mp(1)%lab`, `soil1(j)%mp(ly)%lab` | Soil layer labile mineral P (kg P/ha) |
| $P_{\text{lch},ly}$ | `plch` (`hls_d(j)%lchlabp` at bottom layer; `hls_d(j)%tilelabp` for tile) | Calculated daily per layer in [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L82-L98) (kg P/ha) |
| $Q_{\text{surf}}$ | `surfq(j)` | Surface runoff depth (mm H2O); see [Chapter 2:1](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $\rho_{b,1}$, $\rho_{b,ly}$ | `soil(j)%phys(1)%bd`, `soil(j)%phys(ly)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` ($\text{Mg/m}^{3}$) |
| $d_{1}$ | `soil(j)%phys(1)%d` | [dp](../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` (mm) |
| $k_{d,\text{surf}}$ | `hru(j)%nut%phoskd` | Copied from [p\_soil](../../../introduction-1/basin-1/parameters.bsn/p_soil.md) in `parameters.bsn` (default `175`) |
| $k_{p,\text{perc}}$ | `hru(j)%nut%pperco` | Copied from [p\_perc](../../../introduction-1/basin-1/parameters.bsn/p_perc.md) in `parameters.bsn` (default `10`) |
| $w_{\text{perc},ly}$, $Q_{\text{tile}}$ | `soil(j)%ly(ly)%prk`, `qtile` | Percolation and tile flow (mm H2O); see [Chapter 2:3](../../section-2-hydrology/chapter-2-3-soil-water/README.md) |
| $ST_{ly}$ | `soil(j)%phys(ly)%st` | Layer soil water above wilting point (mm H2O); see [Chapter 2:3](../../section-2-hydrology/chapter-2-3-soil-water/README.md) |

### Changes from SWAT 2009

* Adds 1 to the denominator of Equation 4:2.3.1 to prevent divergence as $\rho_{b,1}\,d_1\,k_{d,\text{surf}} \to 0$, and uses the first HRU soil layer (split to 10 mm during initialization when the input first layer exceeds 19.5 mm).
* Adds surface run-on soluble phosphorus input, layer-by-layer exponential percolation leaching (Equation 4:2.3.2), subsurface tile-drainage soluble phosphorus leaching, and optional gridded groundwater solute exchange hooks (current behavior noted under **Source Code Implementation**).
* Lateral-flow soluble phosphorus is not simulated in this routine.
* Moves input parameters from legacy soil and basin files into the SWAT+ files summarized in Table 4:2-3.

Table 4:2-3: SWAT+ input variables that pertain to soluble P runoff and leaching.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SOL_BD` | `soil(j)%phys(1)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| `PHOSKD` | `hru(j)%nut%phoskd` | [p\_soil](../../../introduction-1/basin-1/parameters.bsn/p_soil.md) in `parameters.bsn` |
| `PPERCO` | `hru(j)%nut%pperco` | [p\_perc](../../../introduction-1/basin-1/parameters.bsn/p_perc.md) in `parameters.bsn` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.3, Eq. 4:2.3.1, Table 4:2-3, pp. 272–273. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=297)
* Sharpley, A. N., C. Gray, C. A. Jones, and C. V. Cole. (1984). A simplified soil and plant phosphorus model: II. Prediction of labile, organic, and sorbed P amounts. *Soil Science Society of America Journal*, 48(4), 805–809.
