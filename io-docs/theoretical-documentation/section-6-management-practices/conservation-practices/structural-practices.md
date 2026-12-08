# Structural Practices and Drainage Water Management

## Erosion control and residue cover

Contour farming follows the slope contours, strip cropping alternates strips of crops and protective cover, and terraces intercept runoff across a hillslope. SWAT+ can represent these practices through the support-practice factor in the Modified Universal Soil Loss Equation (MUSLE). The factor expresses soil loss under the practice relative to soil loss under up-and-down-slope cultivation, with the other erosion factors held fixed. A smaller factor reduces the sediment yield calculated by MUSLE.

The decision-table slope relationships for contouring, strip cropping and terraces are:

$$
P_{\mathrm{contour}}=2.7s+0.26,\qquad
P_{\mathrm{strip}}=f_{\mathrm{strip}}(2.32s+0.36),\qquad
P_{\mathrm{terrace}}=f_{\mathrm{terrace}}(1.4s+0.13)
$$

where:

- $P_{\mathrm{contour}}$, $P_{\mathrm{strip}}$ and $P_{\mathrm{terrace}}$ are dimensionless support-practice factors for the respective practices.
- $s$ is HRU slope as rise over run (m/m, for example 0.05 for 5%).
- $f_{\mathrm{strip}}$ is a dimensionless multiplier of 0.5 for the pasture option and 1 otherwise.
- $f_{\mathrm{terrace}}$ is a dimensionless multiplier of 2 for the sod-outlet option and 1 otherwise.

The erosion calculation uses a composite factor that includes soil erodibility, topography, surface rock fragments and the chosen support practice.

$$
F_{\mathrm{erosion}}=11.8\,\exp(-0.053r)\,K\,P\,LS
$$

where:

- $F_{\mathrm{erosion}}$ is the composite MUSLE coefficient in the model's runoff-energy unit convention, before multiplication by the dimensionless cover factor.
- $r$ is the topsoil rock-fragment content entered as a percentage by mass (percentage points). The coefficient 0.053 is per percentage point.
- $K$ is topsoil erodibility in the SWAT USLE convention ($\mathrm{t\,m^2\,h}/(\mathrm{m^3\,t\,cm})$).
- $P$ is the dimensionless support-practice factor.
- $LS$ is the dimensionless slope-length and steepness factor. The empirical coefficient 11.8 uses the model's runoff-energy unit convention.

Surface residue protects the soil from erosion. Conservation tillage can retain more cover by limiting mechanical mixing or using an implement that mixes less residue into the soil. Filter strips and grassed waterways act on water and sediment after runoff generation. A user-defined BMP applies a further [fixed load reduction](bmp-efficiencies.md). Burning changes surface cover and can change runoff potential through the curve number.

## Drainage and impoundment

A tile drain can flow when the shallow water table rises above the drain. Raising the effective drain elevation makes the drain shallower and requires a higher water table before flow begins. For the basic drainage option, potential drainage scales with excess soil water and the head above the tile.

$$
Q_{\mathrm{tile}}=\min\!\left[Q_{\mathrm{cap}},\,
(SW-FC)\frac{H-H_{\mathrm{tile}}}{H}\,f_{\mathrm{drain}}\right],
\qquad H>H_{\mathrm{tile}},\quad SW>FC
$$

where:

- $Q_{\mathrm{tile}}$ is the unlagged basic tile flow in mm over one day, before the available-water check.
- $Q_{\mathrm{cap}}$ is the drainage coefficient expressed as a maximum depth in mm over one day.
- $SW$ and $FC$ are current profile water and profile field capacity (mm).
- $H$ and $H_{\mathrm{tile}}$ are water-table and drain heights above the soil-profile bottom (mm).
- $f_{\mathrm{drain}}$ is the dimensionless fraction of the resulting drainable water released in a day.

$$
f_{\mathrm{drain}}=
\begin{cases}
1, & T<1\,\mathrm{h},\\
1-\exp(-24\,\mathrm{h}/T), & T\geq 1\,\mathrm{h}.
\end{cases}
$$

where $f_{\mathrm{drain}}$ is the dimensionless drainage fraction, $T$ is the time to drain to field capacity (h), and 24 h is the daily time step. The alternative DRAINMOD-based method uses drain spacing and hydraulic properties in the flux calculation.

A separate lag governs how quickly tile water and nitrate leave storage. When a drain layer is assigned, the daily release fraction for a positive lag above the model's minimum is:

$$
f_{\mathrm{lag}}=1-\exp(-24\,\mathrm{h}/\tau)
$$

where $f_{\mathrm{lag}}$ is the dimensionless fraction of stored tile water or nitrate released that day, and $\tau$ is the tile travel lag (h).

Drainage water management changes the effective depth to influence the water-table threshold. Flow diversion to a saturated buffer changes where drainage water goes. Surface impoundment acts above the soil profile, holding water in an HRU wetland or paddy.

### Source Code Implementation

#### Support-practice parameters and actions

[cons_prac_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cons_prac_read.f90#L36-L47) reads the named practice records. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L88-L95) resolves the name to a row and [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L372-L379) assigns that row's support factor. The default row has `pfac = 1.0` in [landuse_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_data_module.f90#L52-L53). The initialization computes a capped `sl_len`, then uses the uncapped topographic length in the slope-length factor. The unused cap is a suspected bug in `43ce5456`.

[plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L372-L376)

```fortran
        !! set p factor and slope length (ls factor)
        icp = lum_str(ilum)%cons_prac
        xm = .6 * (1. - Exp(-35.835 * hru(iihru)%topo%slope))
        sin_sl = Sin(Atan(hru(iihru)%topo%slope))
        sl_len = amin1 (hru(iihru)%topo%slope_len, cons_prac(icp)%sl_len_mx)
```

The `p_factor` action takes the new factor directly from `const`. `contour`, `stripcrop` and `terrace` use the equations above and leave the slope-length factor and runoff curve number as they were. The special multipliers require the exact `file_pointer` strings `pasture` and `sod_outlet`. These branches apply no bounds to the resulting support factor. They update the same composite factor as [hydro_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L77-L80), which [ero_ysed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L50-L55) uses for sediment yield. See [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1070-L1083), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1086-L1098), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1101-L1115) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1118-L1132).

[actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1105-L1113)

```fortran
            p_factor = hru(j)%lumv%usle_p
            !! set new p factor as function of slope - from cons_practice.lum relationship
            hru(j)%lumv%usle_p = 2.32 * hru(j)%topo%slope + .36
            !! adjust for pasture - above equation is for row crops
            if (d_tbl%act(iac)%file_pointer == "pasture") hru(j)%lumv%usle_p = .5 * hru(j)%lumv%usle_p
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

#### Structural setup, tillage and burning

| Practice or operation | Setup and runtime behavior |
| --- | --- |
| Filter strip | [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) resolves the land-use record. [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L24) and the `fstrip_install` action in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1183-L1201) call the setter. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) copies the activation flag, bounds the drainage-to-filter area ratio to 0–300, defaults nonpositive concentrated-flow fraction to 0.5 and bounds it to 0.1–0.95, and bounds the channelized fraction to 0–0.95. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) tests the flag and calls the edge-of-field routines. |
| Grassed waterway | [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L124-L131) and [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L26-L28) select and set up the named record. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L70-L104) enables a positive index, sets dimensions and roughness, supplies defaults and prepares travel time. The `grassww_install` action sets the activation flag on a match but comments out assignment of the matched index, then calls the setter with `istr1`. That can use zero or a prior lookup index, a suspected bug in `43ce5456`. `grassww_uninstall` clears the flag used by the daily waterway call. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1204-L1233) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L613-L616) |
| Fixed-efficiency BMP | [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L30-L32) applies the land-use record and `user_def_bmp` can apply a record during the run. The setter loads the efficiencies and enables the BMP. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1235-L1249) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L106-L113) |
| Tillage and residue | `till` in the management schedule and `till` or `tillage` in a decision table select a tillage implement. Both select the carbon-model mixing routine when `cswat == 2` and the default mixing routine otherwise. The two routines read the implement's mixing efficiency and depth and use them to redistribute residue into the soil. The action set has no dedicated residue-target switch equivalent to the SWAT 2009 residue operation. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L430-L448) [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L108-L109) [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L204-L207) [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L108-L109) [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L216-L218) |
| Burning | The scheduled `burn` operation calls the burn routine once. It increases or decreases the curve number by the configured change, caps it at 98, and burns the specified fraction of humus, surface residue and aboveground biomass. The decision-table `burn` action calls the same whole-HRU routine inside a plant loop, so an HRU with multiple plant species can have the operation applied repeatedly. This is a suspected bug in `43ce5456`. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L475) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1282) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L31-L68) |
| Septic system | Land-use setup assigns the record before soil initialization creates the biozone. `septic_install` only changes the HRU's record index. It does not create or update the biozone layer. On an HRU that started without a biozone, the daily temperature check can attempt to use an unset layer index once an active record passes the option and year tests. This is a suspected bug in `43ce5456`. [proc_hru.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_hru.f90#L31-L40) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L324-L330) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1162-L1176) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) |
| Wetland or paddy | `impound_off` clears the active storage index, water contents and daily output. `impound_on` attempts a name lookup and calls wetland initialization. The action searches `wet_dat` while the reader fills names in `wet_dat_c`. The initializer crosswalks the HRU's existing configured name. This is a suspected bug in `43ce5456` when the action tries to install a new wetland by name. The separate `weir_height` action can update the outlet height, principal volume and minimum emergency volume for the wetland. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L909-L935) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L939-L953) [wet_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L53-L66) [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L39-L46) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L342) |

The installation actions share an additional lookup risk. `istr1` starts at zero and persists between calls because it is initialized in the declaration. The tile, septic, filter strip and fixed-BMP actions can call the setter for an unmatched non-null name using this shared index. For tile installation the separate assignment of the active tile index verifies the name, but the structural parameters have already been copied by that point. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L59-L61) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1135-L1159) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1162-L1201) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1235-L1253)

#### Tile depth, spacing and flow control

[landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L97-L104) resolves the initial tile name. [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L18-L20) loads the selected tile record at setup, and `tile_install` in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1135-L1159) can replace it during the run. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L27-L49) copies depth, spacing and the other tile properties. It selects the first soil layer whose bottom lies strictly below a positive drain depth. At a layer boundary this selects the next layer. At or below the profile bottom it leaves no assigned drain layer and issues a warning. It sets the lag fraction to zero unless the layer is valid and the lag exceeds 0.01 h. [hydro_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L147-L152) repeats this initialization check, and [swr_substor.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L52-L73) uses the resulting fraction for both water and nitrate.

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
        !! setting tile lage time
        if (hru(j)%lumv%ldrain > 0 .and. sdr(istr)%lag > 0.01) then
          hru(j)%lumv%tile_ttime = 1. - Exp(-24. /sdr(istr)%lag)
        else
          hru(j)%lumv%tile_ttime = 0.
        end if
```

The scheduled `dwm` operation sets effective depth from `op_data3`, which [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L27-L33) reads into `mgt%op3`. It then reselects the drain layer, including disabling the layer at nonpositive or out-of-profile depth. The decision-table `tiledep_control` action sets effective depth from `const` while its execution count is at most the integer part of `const2`, then increments the count. It does not reselect the layer. Both depth-only operations leave spacing and the stored lag fraction unchanged. The stale layer in `tiledep_control` is a suspected bug in `43ce5456`. For example, it can leave a formerly disabled tile with a zero layer index after assigning a valid positive depth. Neither operation installs a tile when the HRU has no active tile record. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L490-L506) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L892-L906) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L180-L195)

[mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L490-L497)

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

[swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L144-L153) and [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L180-L196) require soil layer 2 to be above freezing, an active tile record, positive effective depth, a positive layer index and a shallow water table above the tile. The basin switch selects either the basic equation in [swr_origtile.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_origtile.f90#L19-L31) or DRAINMOD-based drainage, whose spacing-dependent terms are in [swr_drains.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_drains.f90#L136-L152) and [swr_drains.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_drains.f90#L187-L207). The available-water check limits positive flow to soil water above field capacity in [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L199-L217). A different spacing can be supplied by installing a different tile record or through the `tile_dist` calibration parameter. [cal_parm_select.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L247-L249)

The `tileflo_control` action sets saturated-buffer inflow from the tile flow available at that point. `flo_mm` and `max_mm` take the smaller of current flow and the constant. `min_mm` takes the larger value and can exceed available flow, a suspected bug in `43ce5456`. `all_flo` passes current flow, `zero_flo` passes zero and `frac` multiplies current flow by the constant. The HRU controller applies the receiving-area and source-fraction calculations after the action. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L861-L889) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L637-L652)

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [Land-use conservation practice](../../../introduction-1/landuse-and-management/landuse.lum/cons_prac.md), [support factor](../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md), [maximum slope length](../../../introduction-1/landuse-and-management/cons_practice.lum/slp_len_max.md) | Selects the initial support factor. The computed maximum-length adjustment is unused in the slope-length factor. |
| [Topographic slope](../../../introduction-1/hydrology/topography.hyd/slp.md), [slope length](../../../introduction-1/hydrology/topography.hyd/slp_len.md), [soil rock](../../../introduction-1/soils/soils.sol/rock.md) | Supply slope for the practice relationships, length for the topographic factor and rock content for the erosion multiplier. |
| [Decision-table action](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [file pointer](../../../introduction-1/decision-tables/lum.dtl/fp.md), [constant](../../../introduction-1/decision-tables/lum.dtl/const.md), [second constant](../../../introduction-1/decision-tables/lum.dtl/const2.md) | Select actions and records or the pasture and sod-outlet variants. The constants supply the explicit factor or depth, and where applicable the execution count limit. |
| [Management schedule](../../../introduction-1/landuse-and-management/management.sch/README.md), [operation data 3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md), [tillage efficiency](../../../introduction-1/databases/tillage.til/mix_eff.md), [mixing depth](../../../introduction-1/databases/tillage.til/mix_dp.md), [fire record](../../../introduction-1/management-practices/fire.ops/README.md) | Provide scheduled actions, effective depth for `dwm`, tillage implement settings and burn settings. |
| [Filter strip](../../../introduction-1/structural-practices/filterstrip.str/README.md), [grassed waterway](../../../introduction-1/structural-practices/grassedww.str/README.md), [fixed BMP](../../../introduction-1/structural-practices/bmpuser.str/README.md), [septic system](../../../introduction-1/structural-practices/septic.str/README.md), [wetland](../../../introduction-1/wetlands/wetland.wet/README.md) | Named records used in initial setup or looked up by the corresponding actions, with the runtime limitations described above. |
| [Land-use tile pointer](../../../introduction-1/landuse-and-management/landuse.lum/tile.md), [depth](../../../introduction-1/structural-practices/tiledrain.str/dp.md), [spacing](../../../introduction-1/structural-practices/tiledrain.str/dist.md), [drainage time](../../../introduction-1/structural-practices/tiledrain.str/t_fc.md), [lag](../../../introduction-1/structural-practices/tiledrain.str/lag.md), [drainage coefficient](../../../introduction-1/structural-practices/tiledrain.str/drain.md), [basin drainage switch](../../../introduction-1/basin-1/codes.bsn/tiledrain.md) | Select the initial tile record and provide geometry, time scales and maximum drainage rate. The basin switch selects the drainage equation. |

#### Equation-to-code status at 43ce5456

| Equation or rule | Status | Pinned implementation |
| --- | --- | --- |
| Named support factor and maximum slope length at setup | Modified | [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L372-L379) uses the named factor but ignores the computed capped length. |
| Direct decision-table update and three slope relationships | SWAT+ addition | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1070-L1132) assigns the factor from the constant or practice relationship and applies the special multipliers. |
| Composite MUSLE factor | Direct | [hydro_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L77-L80) sets it and [ero_ysed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L50-L55) uses it. |
| Filter-strip setup and grassed-waterway actions | SWAT+ addition | [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L104) sets the parameters. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1183-L1233) handles runtime actions with the lookup issue described above. |
| Named fixed BMP, septic installation and wetland toggles | SWAT+ addition | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1235-L1249), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1162-L1176) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L909-L935) dispatch these actions, with the limitations described above. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L939-L953) updates the outlet height. |
| Tillage mixing and burn operations | Direct | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L430-L448) and [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L475) dispatch the shared calculations. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1282) contains the repeated-burn issue. |
| SWAT 2009 dedicated residue-target operation | Not implemented | The scheduled and decision-table tillage branches dispatch mixing by implement. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L430-L448) |
| Basic tile flow and daily drainage fraction | Modified | [swr_origtile.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_origtile.f90#L19-L31) applies the SWAT 2009 head and time relationship with a short-time branch and discharge cap. |
| DRAINMOD-based flux and tile-spacing controls | Modified | [swr_drains.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_drains.f90#L136-L152) and [swr_drains.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_drains.f90#L187-L207) use geometric and spacing terms. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L27-L29) copies the selected record and [cal_parm_select.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L247-L249) can adjust spacing. |
| Tile lag fraction and export | Direct | [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L45-L49) computes the exponential factor and [swr_substor.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L61-L73) applies it to tile water and nitrate. |
| Valid drain layer, lag threshold and drainage guards | Code-only safeguard | [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L30-L49) checks depth and lag. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L144-L153), [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L180-L196) and [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L199-L217) gate drainage and limit withdrawal. |
| Scheduled and decision-table depth control | SWAT+ addition | [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L490-L506) recomputes the layer, while [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L892-L906) leaves it stale. |
| Tile diversion to a saturated buffer | SWAT+ addition | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L861-L889) selects the amount and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L637-L652) applies the downstream adjustment. |

### Changes from SWAT 2009

SWAT 2009 theory tabulated support factors and slope-length limits for contouring, strip cropping and terraces. SWAT+ can initialize the factor from a named practice and change it through decision-table actions that use explicit slope relationships. The basic drainage option retains the SWAT 2009 head and drainage-time formulation with extra flow limits. Tile setup now uses a named structural record that can be replaced during simulation. [SWAT 2009 theory, section 4:1.1.3](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=282) and [section 6:2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404) (Tier A).

SWAT 2009 also described a scheduled residue target that reduced mixing to preserve surface cover. The SWAT+ tillage actions here use the selected implement's mixing depth and efficiency. [SWAT 2009 Input/Output File Documentation, chapter 33, section 33.2.9](https://swat.tamu.edu/media/69398/ch33_input_ops.pdf#page=13) (Tier A).

### Related literature

- **Tier A (primary checked).** Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, defines the support factor and documents basic tile drainage. The SWAT+ slope equations are from the pinned source. The report is in the [theory bibliography](../../references.md). [Support practices, printed pp. 257–259](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=282) and [basic tile flow, printed p. 377](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404).
- **Tier A (primary checked).** Neitsch et al., *SWAT 2009 Input/Output File Documentation*, describes the historical residue management operation. The manual is in the [theory bibliography](../../references.md). [Chapter 33, section 33.2.9](https://swat.tamu.edu/media/69398/ch33_input_ops.pdf#page=13)
- **Tier C (inherited).** Wischmeier and Smith (1978), *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*, is cited by SWAT 2009 for tabulated support factors. It appears in the [theory bibliography](../../references.md). [Attribution in SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=282)
- **Tier E (code-only safeguard).** The layer-selection check, lag cutoff and operating bounds on filter-strip inputs are implementation rules.
