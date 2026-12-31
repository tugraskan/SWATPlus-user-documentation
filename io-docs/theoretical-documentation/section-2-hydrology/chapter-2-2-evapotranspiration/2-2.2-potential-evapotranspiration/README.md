# 2:2.2 Potential Evapotranspiration

Potential evapotranspiration (PET) was a concept originally introduced by Thornthwaite (1948) as part of a climate classification scheme. He defined PET as the rate at which evapotranspiration would occur from a large area uniformly covered with growing vegetation that has access to an unlimited supply of soil water and that was not exposed to advection or heat storage effects. Because the evapotranspiration rate is strongly influenced by a number of vegetative surface characteristics, Penman (1956) redefined PET as "the amount of water transpired ... by a short green crop, completely shading the ground, of uniform height and never short of water". Penman used grass as his reference crop, but later researchers (Jensen et al., 1990) have suggested that alfalfa at a height of 30 to 50 cm may be a more appropriate choice.

Numerous methods have been developed to estimate PET. Three of these methods have been incorporated into SWAT+: the Penman-Monteith method (Monteith, 1965; Allen, 1986; Allen et al., 1989), the Priestley-Taylor method (Priestley and Taylor, 1972) and the Hargreaves method (Hargreaves et al., 1985). A fourth option is for daily PET values that the user supplies:

* [2:2.2.1 Penman-Monteith Method](2-2.2.1-penman-monteith-method/README.md)
* [2:2.2.2 Priestley-Taylor Method](2-2.2.2-priestley-taylor-method.md)
* [2:2.2.3 Hargreaves Method](2-2.2.3-hargreaves-method.md)
* [2:2.2.4 Reading in Measured or Estimated PET](2-2.2.4-reading-measured-or-estimated-pet.md)

The three PET methods included in SWAT+ vary in the amount of required inputs. The Penman-Monteith method requires solar radiation, air temperature, relative humidity and wind speed. The Priestley-Taylor method requires solar radiation, air temperature and relative humidity. The Hargreaves method requires air temperature only. All three also use the latitude and the day of the year to estimate the sunlight available.

Whichever option is used, SWAT+ multiplies the result by a coefficient set for each hydrologic response unit (HRU). This allows PET to be adjusted to local conditions:

$$E_o = c_{\text{pet}} \cdot E_{o,\text{base}} \qquad \text{2:2.2.1}$$

where:

* $E_o$ is the potential evapotranspiration of the HRU (mm/day),
* $c_{\text{pet}}$ is the potential evapotranspiration coefficient of the HRU (dimensionless), and
* $E_{o,\text{base}}$ is the potential evapotranspiration from the selected option (mm/day).

A coefficient of 1 leaves the result unchanged.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Adjustment of potential evapotranspiration for each HRU | 2:2.2.1 | Direct in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L280) |

The [pet](../../../../introduction-1/basin-1/codes.bsn/pet.md) setting in codes.bsn selects the method for the whole basin in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L115-L278):

| Setting | Method |
| --- | --- |
| `0` (default) | [Priestley–Taylor](2-2.2.2-priestley-taylor-method.md) |
| `1` | [Penman–Monteith](2-2.2.1-penman-monteith-method/README.md) |
| `2` | [Hargreaves](2-2.2.3-hargreaves-method.md) |
| `3` | [Daily values from a file](2-2.2.4-reading-measured-or-estimated-pet.md); read that page before using this setting |

The coefficient is then applied to the result:

[`et_pot.f90#L278-L280`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L278-L280)

```fortran
      end select

      pet_day = hru(j)%hyd%pet_co * pet_day
```

The coefficient is prepared once, when the simulation starts. A value below 0.000001 is replaced by 1, so entering 0 does not switch evapotranspiration off. A value from 0.000001 up to 0.01 is treated as an old Hargreaves coefficient and divided by 0.0023. For example, the old standard value of 0.0023 becomes 1.

[`topohyd_init.f90#L73-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L73-L81)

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

Calibration can change the coefficient, and the new value is used directly.

Simplified HRUs do not use this setting or coefficient. Their method is set by [pet\_flag](../../../../introduction-1/hydrologic-response-units/hru-lte.hru/pet_flag.md) and their coefficient by [et\_co](../../../../introduction-1/hydrologic-response-units/hru-lte.hru/et_co.md), both in hru-lte.hru ([`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L162-L176)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $c_{\text{pet}}$ | `hru(j)%hyd%pet_co` | [pet\_co](../../../../introduction-1/hydrology/hydrology.hyd/harg_pet.md) in hydrology.hyd |
| $E_{o,\text{base}}$ | `pet_day` before the coefficient is applied | Calculated by the selected method |
| $E_o$ | `pet_day` after the coefficient is applied | Calculated |

### Changes from SWAT 2009

* A coefficient for each HRU adjusts potential evapotranspiration, whichever method is used.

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
