# Simulating Active and Failing Systems

An active drainfield treats effluent in the biozone as water passes into the soil below. Accumulated solids and microbial plaque occupy pore space, lowering the saturation storage. Live biomass can increase field capacity by retaining water. The remaining drainable storage is the difference between those two capacities. Hydraulic failure occurs when that difference closes:

$$
S_{\text{sat}} \le S_{\text{fc}}
$$

where $S_{\text{sat}}$ is the biozone water storage capacity at saturation (mm of water), and $S_{\text{fc}}$ is the biozone water storage capacity at field capacity (mm of water, on the same storage basis).

As downward drainage is restricted, water can back up into overlying layers. Once the soil can no longer store the excess, it can pond or leave the surface as runoff. In the historical formulation, upward-moving effluent carries constituents according to the effluent concentration and the transported volume. The model represents hydraulic failure from clogging and prescribes a repair interval. The assumptions start that interval after effluent saturates the overlying soil.

![Figure 6:4-3. Historical schematic of active operation, hydraulic failure and repair.](<../../../../.gitbook/assets/new4 (1).jpg>)

### Source Code Implementation

#### State and transition to failure

`sep(isep)%opt` is the operation state: `0` is not operated, `1` is active, and `2` is failing. An unassigned HRU uses the zero index and its default nonoperating record. `sep(isep)%typ` selects the effluent chemistry, independent of the operation flag. The HRU controller also requires the configured operating year and a positive modelled biozone temperature. Because the flag is stored on the septic record, a transition changes the state seen by every HRU that references that record. The day counter and the pool resets are HRU-specific. Shared operation state can therefore change the treatment of other HRUs without resetting their local pools, a suspected state-scoping bug. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L49-L51) [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L66-L66) [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L19-L24) [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L35-L45) [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L20-L29) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160).

The active branch updates `fc` using the previous stored biomass change and calculates `ul` from porosity, biozone thickness and plaque. The criterion compares those capacities, independent of the current stored water depth. When the criterion is met, the code clamps `ul` to `fc` and changes the flag. The routine continues through the remaining active equations on that call. The failed-only branch takes effect on subsequent eligible calls if the record is still failing. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L208) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L309).

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204)

```fortran
    if(soil(j)%phys(bz_lyr)%ul.le.soil(j)%phys(bz_lyr)%fc) then
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%fc
      sep(isep)%opt  = 2
    endif
```

#### Failed-system drainage and repair

At the failing biozone layer the matrix drainage routine sets the travel time to `1.e10` hours. That makes the exponential percolation factor effectively zero in single precision. The active branch instead derives conductivity, clamps travel time to at least 2 hours and caps the biozone percolation depth at 24 times the adjusted conductivity. The active travel-time expression subtracts field capacity in mm from travel time in hours, a suspected bug already recorded for this commit. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L102).

General soil saturation-excess routing shifts water above a layer's upper storage limit upward. If excess reaches the top, the routine first tries to redistribute it into deeper layers. Any remainder can contribute to runoff or surface storage depending on the HRU's storage configuration. The septic failing branch supplies no separate effluent runoff or upward effluent nutrient load. Its local `qsrf` is set to zero and unused, and `qstemm` has only zero assignments. General saturation-excess runoff can still occur from other water inputs. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L96) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L131-L134) [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L69) [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L71-L93) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L107-L110) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51).

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L135-L140)

```fortran
      ! increment the number of failing days
      if(sep_tsincefail(j)>0) sep_tsincefail(j) = sep_tsincefail(j) + 1

      ! convert the failing system into an active system if duration of failing ends
      if (sep_tsincefail(j) >= sep(isep)%tfail) then
         sep(isep)%opt  = 1
```

The failure counter starts at zero. Neither the transition to failure nor saturation-excess routing sets it to a positive value. The increment therefore cannot start, a suspected bug. A positive `tfail` is never reached by elapsed failure days. A zero or negative `tfail` satisfies the comparison on the first eligible failing call and resets the operation flag, saturation and field capacities, selected nutrient pools, biomass, plaque, biochemical oxygen demand and fecal coliform. That call then returns. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L135-L160) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204).

| Input | How SWAT+ uses it |
| --- | --- |
| [operation](../../../../introduction-1/structural-practices/septic.str/operation.md) and [yr](../../../../introduction-1/structural-practices/septic.str/yr.md) | Set initial operation state and the earliest year of the biozone call. |
| [typ](../../../../introduction-1/structural-practices/septic.str/typ.md) | Selects effluent chemistry. The failure transition writes `opt` and leaves `typ` unchanged. |
| [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md) | Supplies the threshold compared with the HRU's failure counter (days). |
| [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md), [fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), and [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md) | Supply thickness, biomass density and field-capacity coefficients used to calculate the capacities tested for failure. Thickness also scales the capacity reset on repair. |
| [soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md) | Supplies the layer's saturated conductivity for the active biozone percolation adjustment. |

| Equation or behavior | Status | SWAT+ implementation at 43ce5456 |
| --- | --- | --- |
| Saturation capacity at or below field capacity | Direct | Tests `ul <= fc` and sets the failing flag. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L204) |
| Clamp saturation capacity to field capacity at failure | Code-only safeguard | Sets `ul = fc` at the transition. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204) |
| Drainage during active operation | Modified | Uses the adjusted conductivity, travel-time floor and percolation cap. The travel-time expression has a units defect. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L102) |
| Restrict downward percolation during failure | Modified | Uses the standard percolation expression with a very large travel time. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L86-L96) |
| Upward movement and surface overflow | Modified | General saturation excess can move upward, be redistributed, enter runoff or go to surface storage. [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L93) |
| Transport failing septic effluent and its constituents to the surface | Not implemented | The failing branch returns before active loading and contains no effluent export calculation. The inflow depth has no nonzero producer. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L175) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) |
| Start counting after overlying soil saturates | Not implemented | The counter is zero at initialization and the increment requires a positive value. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L140) |
| Repair at the configured interval | Modified | Reset logic exists, but with the counter stuck at zero it is reachable only for a nonpositive interval on an eligible failing call. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L135-L160) |

### Changes from SWAT 2009

The original schematic shows a failed drainfield backing up, followed by repair and renewed operation. The pinned source carries the hydraulic capacity threshold and a repair branch. A zero effluent inflow and an unstarted failure counter interrupt the historical sequence. Runoff from general saturation excess remains possible.

### Related literature

- **Tier A (primary checked)** — Neitsch et al. (2011), SWAT 2009 theoretical documentation, §6:4.1.8 and §6:4.2.1. The original SWAT model states the failure criterion and repair sequence in prose. The inequality above expresses that criterion without assigning it a new equation number. Listed in the [references](../../../references.md). [TR-406, pp. 402–405](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=430)
- **Tier C (inherited)** — Siegrist et al. (2005), report WU-HT-00-27, is the biozone modelling reference cited by SWAT 2009. Listed in the [references](../../../references.md).
- **Tier E (code-only safeguard)** — The capacity clamp and large failing-layer travel time are implementation choices.
