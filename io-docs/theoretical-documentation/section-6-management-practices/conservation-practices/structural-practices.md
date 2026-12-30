# Structural Practices and Drainage Water Management

### Erosion Control and Residue Cover

Contour farming follows hillslope contours, strip cropping alternates crops with protective cover strips, and terraces intercept runoff across a hillslope. These practices modify the support-practice factor in the Modified Universal Soil Loss Equation (MUSLE), which expresses soil loss relative to up-and-down-slope cultivation with all other erosion factors held constant. A smaller factor reduces predicted sediment yield.

Slope-based relationships for contouring, strip cropping, and terraces are:

$$
P_{\mathrm{contour}} = 2.7 s + 0.26, \qquad
P_{\mathrm{strip}} = f_{\mathrm{strip}} (2.32 s + 0.36), \qquad
P_{\mathrm{terrace}} = f_{\mathrm{terrace}} (1.4 s + 0.13)
$$

where:

* $P_{\mathrm{contour}}$, $P_{\mathrm{strip}}$, and $P_{\mathrm{terrace}}$ are dimensionless support-practice factors,
* $s$ is HRU slope as rise over run (m/m, e.g., 0.05 for 5%),
* $f_{\mathrm{strip}}$ is a dimensionless multiplier equal to 0.5 for pasture strip cropping and 1 otherwise, and
* $f_{\mathrm{terrace}}$ is a dimensionless multiplier equal to 2 for sod-outlet terraces and 1 otherwise.

The composite erosion factor combines rock-fragment protection, soil erodibility, the support-practice factor, and topography:

$$
F_{\mathrm{erosion}} = 11.8 \, \exp(-0.053 r) \, K \, P \, LS
$$

where:

* $F_{\mathrm{erosion}}$ is the composite MUSLE factor in the model's runoff-energy convention before multiplication by the dimensionless cover factor,
* $r$ is topsoil rock-fragment content by mass (percentage points; 0.053 is per percentage point),
* $K$ is topsoil erodibility ($\mathrm{t\,m^2\,h/(m^3\,t\,cm)}$),
* $P$ is the dimensionless support-practice factor, and
* $LS$ is the dimensionless slope-length and steepness factor.

Surface residue protects soil from detachment. Conservation tillage preserves cover by using implements that invert or mix less residue into the soil. Filter strips and grassed waterways attenuate runoff constituents after erosion, a user-defined BMP applies a further [fixed load reduction](bmp-efficiencies.md), and burning removes surface cover while adjusting runoff potential through the curve number.

### Drainage and Impoundment

A subsurface tile drain flows when the shallow water table rises above the drain elevation; raising the effective drain elevation (drainage water management) increases the water-table threshold required to initiate drainage. Under the basic drainage formulation, potential daily tile flow scales with excess profile water and head above the tile:

$$
Q_{\mathrm{tile}} = \min\!\left[Q_{\mathrm{cap}}, \,
(SW - FC) \frac{H - H_{\mathrm{tile}}}{H} \, f_{\mathrm{drain}}\right],
\qquad H > H_{\mathrm{tile}}, \quad SW > FC
$$

where:

* $Q_{\mathrm{tile}}$ is the unlagged basic tile flow (mm/day) before the profile available-water check,
* $Q_{\mathrm{cap}}$ is the drainage coefficient (mm/day),
* $SW$ and $FC$ are current soil-profile water content and field capacity (mm),
* $H$ and $H_{\mathrm{tile}}$ are water-table and tile-drain heights above the profile bottom (mm), and
* $f_{\mathrm{drain}}$ is the dimensionless daily drainage fraction.

The daily drainage fraction depends on the time required to drain to field capacity:

$$
f_{\mathrm{drain}} =
\begin{cases}
1, & T < 1\,\mathrm{h}, \\
1 - \exp(-24\,\mathrm{h} / T), & T \geq 1\,\mathrm{h}.
\end{cases}
$$

where:

* $f_{\mathrm{drain}}$ is the dimensionless daily drainage fraction,
* $T$ is the time to drain the soil profile to field capacity (h), and
* 24 h is the daily time step.

An alternative Hooghoudt/DRAINMOD-based formulation computes drainage flux using drain spacing and lateral hydraulic conductivity. Stored tile water and nitrate are then released using a separate lag fraction:

$$
f_{\mathrm{lag}} = 1 - \exp(-24\,\mathrm{h} / \tau)
$$

where:

* $f_{\mathrm{lag}}$ is the dimensionless daily release fraction from tile storage,
* $\tau$ is the tile travel lag time (h), and
* 24 h is the daily time step.

Flow diversion routes part of tile outflow toward a saturated buffer, and surface impoundment stores water above the soil profile in an HRU wetland or paddy.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Support factor setup and slope-length cap | $P$ | Modified in [`plant_init.f90#L372-L379`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L372-L379): assigns `pfac`, computes capped `sl_len`, but uses uncapped `topo%slope_len` in `usle_ls`. |
| Support-practice actions (`p_factor`, `contour`, `stripcrop`, `terrace`) | $P_{\mathrm{contour}}$, $P_{\mathrm{strip}}$, $P_{\mathrm{terrace}}$ | SWAT+ addition in [`actions.f90#L1070-L1132`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1070-L1132) with no bounds on resulting `usle_p` and unchanged `usle_ls` and CN. |
| Composite MUSLE factor | $F_{\mathrm{erosion}}$ | Direct in [`hydro_init.f90#L77-L80`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L77-L80) and [`ero_ysed.f90#L50-L55`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L50-L55). |
| Structural setup (`fstrip_install`, `grassww_install`, `user_def_bmp`, `septic_install`, `impound_on`) | SWAT+ addition | Dispatched via [`structure_set_parms.f90#L51-L116`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L116) and [`actions.f90#L909-L953`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L909-L953), [`#L1135-L1253`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1135-L1253) (with lookup/init defects in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md)). |
| Tillage mixing and burn operations | Direct | Scheduled and action dispatches call shared mixing/burn routines ([`mgt_sched.f90#L343-L350`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350), [`#L466-L475`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L475); [`actions.f90#L430-L448`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L430-L448), [`#L1263-L1282`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1282)); action `burn` repeats `pl_burnop` per plant. |
| Dedicated residue-target operation | Not implemented | Tillage actions use implement mixing efficiency and depth only (see [Tillage](../general-management/tillage/README.md)). |
| Basic tile flow and drainage fraction | $Q_{\mathrm{tile}}$, $f_{\mathrm{drain}}$ | Modified in [`swr_origtile.f90#L19-L31`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_origtile.f90#L19-L31) with `< 1.` h branch and `drain_co` cap. |
| DRAINMOD flux and spacing control | Modified | Spacing-dependent flux in [`swr_drains.f90#L187-L207`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_drains.f90#L187-L207); spacing calibrated via `tile_dist` ([`cal_parm_select.f90#L247-L249`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L247-L249)). |
| Tile lag fraction and release | $f_{\mathrm{lag}}$ | Direct for `lag > 0.01` h in [`structure_set_parms.f90#L45-L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L45-L49), [`hydro_init.f90#L148-L152`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L148-L152), and [`swr_substor.f90#L61-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L61-L73) (sets `0.` if `lag <= 0.01`). |
| Depth control (`dwm`, `tiledep_control`) and saturated buffer (`tileflo_control`) | SWAT+ addition | `dwm` reselects `ldrain` ([`mgt_sched.f90#L490-L506`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L490-L506)); `tiledep_control` skips reselection ([`actions.f90#L892-L906`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L892-L906)); `tileflo_control` and buffer routing run at [`actions.f90#L861-L889`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L861-L889) and [`hru_control.f90#L637-L652`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L637-L652). |

#### Support practices, structural installation, and burning

[`cons_prac_read.f90#L36-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cons_prac_read.f90#L36-L47) reads named conservation records (struct default `pfac = 1.0` in [`landuse_data_module.f90#L52-L53`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_data_module.f90#L52-L53)), resolved in [`landuse_read.f90#L88-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L88-L95). For `plant_init` slope-length handling and `actions` USLE updates, see [Topographic Factor](../../section-4-erosion/sediment/musle/topographic-factor.md) and [Support Practice Factor](../../section-4-erosion/sediment/musle/support-practice-factor.md).

In [`actions.f90#L59-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L59-L61), `istr1` persists across calls, so unmatched non-`"null"` names in `tile_install`, `septic_install`, `fstrip_install`, `grassww_install` (where `istr1 = istr` is commented out), and `user_def_bmp` can invoke `structure_set_parms` with `0` or a stale index. In addition, `septic_install` updates `iseptic(j)` without splitting a biozone layer created prior to `soils_init` ([`proc_hru.f90#L31-L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_hru.f90#L31-L40), [`soils_init.f90#L324-L330`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L324-L330), [`hru_control.f90#L414-L419`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)); `impound_on` searches `wet_dat` while [`wet_read.f90#L53-L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L53-L66) populates `wet_dat_c` (used by [`wet_initial.f90#L39-L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L39-L46)); and decision-table `burn` calls HRU-wide [`pl_burnop.f90#L31-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L31-L68) inside a plant loop ([`actions.f90#L1263-L1282`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1282)). For daily routing checks of wetlands, filter strips, waterways, and fixed BMPs, see [`hru_control.f90#L334-L342`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L342) and [`#L607-L621`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L621).

#### Tile depth, layer assignment, and flow control

Initial tile records are matched in [`landuse_read.f90#L97-L104`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L97-L104) and loaded in [`structure_init.f90#L18-L20`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L18-L20) (see [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) for `swr_substor` subsurface lag details):

[`structure_set_parms.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L27-L43)

```fortran
      case ("tiledrain")
        hru(j)%sdr = sdr(istr)
        hru(j)%lumv%sdr_dep = sdr(istr)%depth
        !! define soil layer the drainage tile is in
        if (sdr(istr)%depth > 0) then
          hru(j)%lumv%ldrain = 0
          do jj = 1, soil(j)%nly
            if (hru(j)%lumv%sdr_dep < soil(j)%phys(jj)%d) hru(j)%lumv%ldrain = jj
            if (hru(j)%lumv%sdr_dep < soil(j)%phys(jj)%d) exit
          end do
          !! a tile at or below the bottom of the soil profile has no layer to drain
          if (hru(j)%lumv%ldrain == 0) write (9001,*) "WARNING: tile drain ", trim(sdr(istr)%name), " at ",       &
            sdr(istr)%depth, " mm is not above the bottom of the soil profile (", soil(j)%zmx, " mm) in HRU ", j,     &
            ": no tile flow is simulated there"
        else
          hru(j)%lumv%ldrain = 0
        end if
```

Scheduled `dwm` reads `op_data3` into `mgt%op3` ([`read_mgtops.f90#L27-L33`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L27-L33)) and reselects `ldrain` (`tiledep_control` skips layer reselection):

[`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L490-L497)

```fortran
          case ("dwm")    !! set drain depth for drainage water management
            hru(j)%lumv%sdr_dep = mgt%op3
            if (hru(j)%lumv%sdr_dep > 0) then
              hru(j)%lumv%ldrain = 0
              do jj = 1, soil(j)%nly
                if (hru(j)%lumv%sdr_dep < soil(j)%phys(jj)%d) hru(j)%lumv%ldrain = jj
                if (hru(j)%lumv%sdr_dep < soil(j)%phys(jj)%d) exit
              end do
```

Daily tile drainage requires unfrozen layer 2, an active tile record, positive `sdr_dep` and `ldrain`, and `wt_shall > d`, with total withdrawal capped to profile water above field capacity ([`swr_percmain.f90#L144-L154`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L144-L154), [`#L180-L217`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L180-L217)). Setting `lag <= 0.01` h sets `tile_ttime = 0.` (trapping tile water in `bss(3,j)`), `tileflo_control` `min_mm` can exceed available flow, and saturated-buffer routing overwrites `hru(hru_rcv)%sb%inflo` before computing remaining `qtile` ([`hru_control.f90#L648-L650`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L648-L650)). All suspected defects cited here are recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Practice factors $P, P_{\mathrm{contour}}, P_{\mathrm{strip}}, P_{\mathrm{terrace}}$ | `hru(j)%lumv%usle_p` | [`usle_p`](../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) via [`cons_prac`](../../../introduction-1/landuse-and-management/landuse.lum/cons_prac.md) and [`slp_len_max`](../../../introduction-1/landuse-and-management/cons_practice.lum/slp_len_max.md) |
| Multipliers $f_{\mathrm{strip}}, f_{\mathrm{terrace}}$ | `0.5` (`pasture`), `2.` (`sod_outlet`), else `1.` | Decision-table [`fp`](../../../introduction-1/decision-tables/lum.dtl/fp.md) |
| Slope $s$ and topographic factor $LS$ | `topo%slope`, `lumv%usle_ls` | [`slp`](../../../introduction-1/hydrology/topography.hyd/slp.md), [`slp_len`](../../../introduction-1/hydrology/topography.hyd/slp_len.md) |
| Composite factor $F_{\mathrm{erosion}}, K, r$ | `usle_mult`, `usle_k`, `rock` | [`rock`](../../../introduction-1/soils/soils.sol/rock.md) and top-layer soil erodibility |
| Tile flow, cap, and depth $Q_{\mathrm{tile}}, Q_{\mathrm{cap}}, H_{\mathrm{tile}}$ | `qtile`, `drain_co`, `zmx - sdr_dep` | [`drain`](../../../introduction-1/structural-practices/tiledrain.str/drain.md), [`dp`](../../../introduction-1/structural-practices/tiledrain.str/dp.md), [`tile`](../../../introduction-1/landuse-and-management/landuse.lum/tile.md), [`tiledrain`](../../../introduction-1/basin-1/codes.bsn/tiledrain.md) |
| Drainage time, lag, and spacing $T, \tau$ | `sdr%time`, `sdr%lag`, `sdr%dist` | [`t_fc`](../../../introduction-1/structural-practices/tiledrain.str/t_fc.md), [`lag`](../../../introduction-1/structural-practices/tiledrain.str/lag.md), [`dist`](../../../introduction-1/structural-practices/tiledrain.str/dist.md) |
| Decision-table, schedule, and structure inputs | `act_typ`, `const`, `const2`, `op_data3` | [`act_typ`](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [`const`](../../../introduction-1/decision-tables/lum.dtl/const.md), [`const2`](../../../introduction-1/decision-tables/lum.dtl/const2.md), [`management.sch`](../../../introduction-1/landuse-and-management/management.sch/README.md), [`op_data3`](../../../introduction-1/landuse-and-management/management.sch/op_data3.md), [`mix_eff`](../../../introduction-1/databases/tillage.til/mix_eff.md), [`mix_dp`](../../../introduction-1/databases/tillage.til/mix_dp.md), [`fire.ops`](../../../introduction-1/management-practices/fire.ops/README.md), [`filterstrip.str`](../../../introduction-1/structural-practices/filterstrip.str/README.md), [`grassedww.str`](../../../introduction-1/structural-practices/grassedww.str/README.md), [`bmpuser.str`](../../../introduction-1/structural-practices/bmpuser.str/README.md), [`septic.str`](../../../introduction-1/structural-practices/septic.str/README.md), [`wetland.wet`](../../../introduction-1/wetlands/wetland.wet/README.md) |

### Changes from SWAT 2009

* SWAT 2009 tabulated support factors and slope-length limits for contouring, strip cropping, and terraces; SWAT+ initializes the support factor from a named conservation record and updates it via decision-table slope relationships (`contour`, `stripcrop`, `terrace`, or `p_factor`).
* Tile drainage uses named structural records (`tiledrain.str`) that can be replaced at runtime or adjusted in depth via `dwm` and `tiledep_control`, retaining the SWAT 2009 basic head-and-drainage-time equation alongside the DRAINMOD spacing-dependent option, layer-selection checks, and lag threshold.
* SWAT+ replaces the historical scheduled residue-target operation with implement-based tillage mixing and adds decision-table saturated-buffer flow diversion (`tileflo_control`).

### Related literature

* Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, support practices (Section 4:1.1.3, pp. 257–259; [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=282)) and basic tile drainage (Section 6:2.2, p. 377; [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404); included in the [theory references](../../references.md)).
* Neitsch et al. (2010), *SWAT 2009 Input/Output File Documentation*, chapter 33, section 33.2.9, historical residue management operation ([PDF](https://swat.tamu.edu/media/69398/ch33_input_ops.pdf#page=13); included in the [theory references](../../references.md)).
* Wischmeier and Smith (1978), *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*, cited by SWAT 2009 for tabulated support factors (included in the [theory references](../../references.md)).
