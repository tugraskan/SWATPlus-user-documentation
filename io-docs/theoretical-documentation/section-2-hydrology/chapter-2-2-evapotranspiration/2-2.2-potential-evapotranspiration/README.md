# 2:2.2 Potential Evapotranspiration

Potential evapotranspiration (PET) was a concept originally introduced by Thornthwaite (1948) as part of a climate classification scheme. He defined PET as the rate at which evapotranspiration would occur from a large area uniformly covered with growing vegetation that has access to an unlimited supply of soil water and that was not exposed to advection or heat storage effects. Because the evapotranspiration rate is strongly influenced by a number of vegetative surface characteristics, Penman (1956) redefined PET as "the amount of water transpired ... by a short green crop, completely shading the ground, of uniform height and never short of water". Penman used grass as his reference crop, but later researchers (Jensen et al., 1990) have suggested that alfalfa at a height of 30 to 50 cm may be a more appropriate choice.

Numerous methods have been developed to estimate PET. Three of these methods have been incorporated into SWAT+: the Penman-Monteith method (Monteith, 1965; Allen, 1986; Allen et al., 1989), the Priestley-Taylor method (Priestley and Taylor, 1972) and the Hargreaves method (Hargreaves et al., 1985). The model can also use daily measured or estimated PET values supplied as external station records:

* [2:2.2.1 Penman-Monteith Method](2-2.2.1-penman-monteith-method/README.md)
* [2:2.2.2 Priestley-Taylor Method](2-2.2.2-priestley-taylor-method.md)
* [2:2.2.3 Hargreaves Method](2-2.2.3-hargreaves-method.md)
* [2:2.2.4 Reading in Measured or Estimated PET](2-2.2.4-reading-measured-or-estimated-pet.md)

The three PET methods included in SWAT+ vary in the amount of required inputs. The Penman-Monteith method requires solar radiation, air temperature, relative humidity and wind speed. The Priestley-Taylor method requires solar radiation, air temperature and relative humidity. The Hargreaves method requires air temperature only.

Regardless of which method supplies the base daily PET estimate, SWAT+ multiplies it by an HRU-level potential evapotranspiration coefficient:

$$E_o = c_{\text{pet}} \cdot E_{o,\text{base}} \qquad \text{2:2.2.1}$$

where:

* $E_o$ is the adjusted HRU potential evapotranspiration (millimeters per day),
* $c_{\text{pet}}$ is the dimensionless HRU potential evapotranspiration multiplier, and
* $E_{o,\text{base}}$ is the method-specific potential evapotranspiration before scaling (millimeters per day).

See **Source Code Implementation** below for the PET method selector, HRU scaling coefficient, and current implementation notes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| PET method dispatch | — | [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L115-L278) selects Priestley–Taylor (`0`), Penman–Monteith (`1`), Hargreaves (`2`), or station PET (`3`) via `bsn_cc%pet`. |
| HRU PET multiplier scaling | 2:2.2.1 | Direct ([`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L278-L280)), scaling `pet_day` after `select case` using `pet_co` initialized in [`topohyd_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L73-L81). |

[`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L115-L280) dispatches on [pet](../../../../introduction-1/basin-1/codes.bsn/pet.md) in `codes.bsn` (`bsn_cc%pet`):

* `0` (default): Priestley–Taylor method ([2:2.2.2](2-2.2.2-priestley-taylor-method.md)).
* `1`: Penman–Monteith method ([2:2.2.1](2-2.2.1-penman-monteith-method/README.md)), which also computes maximum plant transpiration `ep_max` (capped against `pet_day` before the `pet_co` multiplier at `#L280`).
* `2`: Hargreaves method ([2:2.2.3](2-2.2.3-hargreaves-method.md)).
* `3`: Station PET `wst(iwst)%weat%pet` ([2:2.2.4](2-2.2.4-reading-measured-or-estimated-pet.md); based on source reading, [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L199-L210) unconditionally overwrites `wst(iwst)%weat%pet` with Hargreaves PET each day).

During HRU initialization in [`topohyd_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L73-L81), `pet_co` values below `1.e-6` are set to `1.`, and values in `[1.e-6, 0.01)` are divided by `0.0023` for compatibility with legacy `harg_pet` coefficient inputs.

Post-selection HRU PET scaling in [`et_pot.f90#L278-L280`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L278-L280):

```fortran
      end select

      pet_day = hru(j)%hyd%pet_co * pet_day
```

Legacy `harg_pet` compatibility scaling during HRU initialization in [`topohyd_init.f90#L73-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L73-L81):

```fortran
        hru(ihru)%hyd%pet_co = hyd_db(ihyd_db)%pet_co
        !! changing hrg_pet to pet_co - works for old harg_pet input and new pet_co
        if (hru(ihru)%hyd%pet_co < 1.e-6) then
          hru(ihru)%hyd%pet_co = 1.
        else
          if (hru(ihru)%hyd%pet_co < 0.01) then
            hru(ihru)%hyd%pet_co = hru(ihru)%hyd%pet_co / .0023
          end if
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $c_{\text{pet}}$ | `hru(j)%hyd%pet_co` | [pet\_co](../../../../introduction-1/hydrology/hydrology.hyd/harg_pet.md) in `hydrology.hyd` (initialized in [`topohyd_init.f90#L73-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L73-L81)) |
| $E_{o,\text{base}}$ | `pet_day` (before `#L280`) | Unscaled method-specific PET (`mm d^-1`, computed in the selected [`et_pot.f90#L115-L278`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L115-L278) branch) |
| $E_o$ | `pet_day` (after `#L280`) | Calculated HRU potential evapotranspiration (`mm d^-1`) |

### Changes from SWAT 2009

* Adds an HRU-level PET multiplier (`pet_co`) applied uniformly across all PET methods after method selection, with automatic compatibility rescaling (values in `[1.e-6, 0.01)` divided by `0.0023`) for legacy Hargreaves inputs.
* Uses Priestley–Taylor (`0`) as the default method selector value.

### Related literature

* Allen, R. G. (1986). A Penman for all seasons. *Journal of Irrigation and Drainage Engineering*, 112(4), 348–368.
* Allen, R. G., M. E. Jensen, J. L. Wright, and R. D. Burman. (1989). Operational estimates of reference evapotranspiration. *Agronomy Journal*, 81(4), 650–662. [DOI](https://doi.org/10.2134/agronj1989.00021962008100040019x)
* Hargreaves, G. L., G. H. Hargreaves, and J. P. Riley. (1985). Agricultural benefits for Senegal River Basin. *Journal of Irrigation and Drainage Engineering*, 111(2), 113–124. [DOI](https://doi.org/10.1061/%28ASCE%290733-9437%281985%29111%3A2%28113%29)
* Jensen, M. E., R. D. Burman, and R. G. Allen (eds.). (1990). *Evapotranspiration and Irrigation Water Requirements*. ASCE Manuals and Reports on Engineering Practice No. 70, ASCE, New York.
* Monteith, J. L. (1965). Evaporation and the environment. *Symposia of the Society for Experimental Biology*, 19, 205–234.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2.2, p. 125. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=148)
* Penman, H. L. (1956). Evaporation: An introductory survey. *Netherlands Journal of Agricultural Science*, 4, 7–29.
* Priestley, C. H. B., and R. J. Taylor. (1972). On the assessment of surface heat flux and evaporation using large-scale parameters. *Monthly Weather Review*, 100(2), 81–92. [DOI](https://doi.org/10.1175/1520-0493%281972%29100%3C0081%3AOTAOSH%3E2.3.CO%3B2)
* Thornthwaite, C. W. (1948). An approach toward a rational classification of climate. *Geographical Review*, 38(1), 55–94.
