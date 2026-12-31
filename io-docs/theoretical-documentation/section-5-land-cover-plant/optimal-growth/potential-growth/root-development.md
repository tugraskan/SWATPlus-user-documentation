# Root Development

The amount of total plant biomass partitioned to the root system is 30-50% in seedlings and decreases to 5-20% in mature plants (Jones, 1985). SWAT+ varies the fraction of total biomass in roots between a value at emergence and a value at maturity, 0.40 and 0.20 by default. For annuals, the daily root biomass fraction is calculated with the equation:

$$fr_{\text{root}} = fr_{\text{root},1} - \left(fr_{\text{root},1} - fr_{\text{root},2}\right)\,fr_{\text{PHU}} \qquad \text{5:2.1.22}$$

where:

- $fr_{\text{root}}$ is the fraction of total biomass partitioned to roots on a given day
- $fr_{\text{root},1}$ is the root fraction at emergence
- $fr_{\text{root},2}$ is the root fraction at maturity
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated, no greater than 1

For annuals harvested below ground, the root fraction at maturity is 0.70. For perennials, including trees, the root fraction changes with the age of the plant and reaches its mature value after one fifth of the years needed for full development:

$$fr_{\text{root}} = fr_{\text{root},1} - \left(fr_{\text{root},1} - fr_{\text{root},2}\right)\,\frac{yr_{\text{cur}}}{0.2\,yr_{\text{fulldev}}} \qquad \text{if } yr_{\text{cur}} < 0.2\,yr_{\text{fulldev}} \qquad \text{5:2.1.23}$$

where:

- $fr_{\text{root}}$ is the fraction of total biomass partitioned to roots
- $fr_{\text{root},1}$ and $fr_{\text{root},2}$ are the root fractions of a young and a mature plant
- $yr_{\text{cur}}$ is the age of the plant (years)
- $yr_{\text{fulldev}}$ is the number of years for the species to reach full development (years)

Older perennials use $fr_{\text{root},2}$.

Calculation of root depth varies according to plant type. For perennials, including trees, the root depth increases with the age of the plant toward the maximum rooting depth of the species:

$$z_{\text{root}} = z_{\text{plant,mx}}\,\left(1 - \exp\left(-k_{\text{root}}\,yr_{\text{cur}}\right)\right) \qquad \text{5:2.1.24}$$

where:

- $z_{\text{root}}$ is the depth of root development in the soil (mm)
- $z_{\text{plant,mx}}$ is the maximum rooting depth of the plant species (mm)
- $k_{\text{root}}$ is the root depth rate coefficient (1/year)
- $yr_{\text{cur}}$ is the age of the plant (years), no greater than the years needed for full development

The simulated root depth for annuals increases linearly from 25.4 mm at the beginning of the growing season to the maximum rooting depth of the plant at $fr_{\text{PHU}} = 0.40$:

$$z_{\text{root}} = 2.5\,fr_{\text{PHU}}\,z_{\text{plant,mx}} \qquad \text{if } fr_{\text{PHU}} \le 0.40 \qquad \text{5:2.1.25}$$

where:

- $z_{\text{root}}$ is the depth of root development in the soil on a given day (mm)
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated on a given day
- $z_{\text{plant,mx}}$ is the maximum rooting depth of the plant species (mm)

$$z_{\text{root}} = z_{\text{plant,mx}} \qquad \text{if } fr_{\text{PHU}} > 0.40 \qquad \text{5:2.1.26}$$

where:

- $z_{\text{root}}$ is the depth of root development (mm)
- $z_{\text{plant,mx}}$ is the maximum rooting depth of the plant species (mm)
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated

Roots of any plant never extend below the bottom of the soil profile, which is the bottom of its deepest layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Root fraction of annuals | 5:2.1.22 | Implemented with each species' two root fractions |
| Root fraction of perennials | 5:2.1.23 | SWAT+ equation based on plant age |
| Root depth of perennials | 5:2.1.24 | SWAT+ equation based on plant age; SWAT 2009 equation 5:2.1.22 is not used; see known implementation issues below |
| Root depth of annuals | 5:2.1.25, 5:2.1.26 | Implemented, then limited to the soil profile |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{root}}$ | `pcom(j)%plg(ipl)%root_frac` | Calculated in `pl_root_gro` |
| $fr_{\text{root},1}$, $fr_{\text{root},2}$ | `pldb(idp)%rsr1`, `rsr2` | [rt_st_beg](../../../../introduction-1/databases/plants.plt/rt_st_beg.md), [rt_st_end](../../../../introduction-1/databases/plants.plt/rt_st_end.md) |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | See [Canopy Cover and Height](canopy-cover-and-height.md) |
| $yr_{\text{cur}}$ | `curyr_mat` | Plant age; see [Trees](biomass-production/modification-of-biomass-calculation-for-trees.md) |
| $yr_{\text{fulldev}}$ | `pldb(idp)%mat_yrs` | [yrs_mat](../../../../introduction-1/databases/plants.plt/yrs_mat.md) |
| $z_{\text{root}}$ | `pcom(j)%plg(ipl)%root_dep` | Calculated in `pl_root_gro` |
| $z_{\text{plant,mx}}$ | `1000. * pldb(idp)%rdmx` | [rt_dp_max](../../../../introduction-1/databases/plants.plt/untitled-7.md), in meters |
| $k_{\text{root}}$ | `pldb(idp)%rt_depco` | [rt_depco](../../../../introduction-1/databases/plants.plt/rt_depco.md) |

**Defaults.** Values of zero or less are replaced at startup. [plantparm_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L26-L28):

```fortran
        if (pldb(ic)%rsr1 <= 0.0) pldb(ic)%rsr1 = 0.4
        if (pldb(ic)%rsr2 <= 0.0) pldb(ic)%rsr2 = 0.2
        if (pldb(ic)%rt_depco <= 0.0) pldb(ic)%rt_depco = 0.2
```

Annuals harvested below ground get a mature root fraction of 0.7. [plantparm_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L34-L36):

```fortran
        if (pldb(ic)%typ == "warm_annual_tuber" .or. pldb(ic)%typ == "cold_annual_tuber") then
           pldb(ic)%rsr2 = 0.7
        end if
```

**Root depth.** [pl_root_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L22-L28):

```fortran
      if (pldb(idp)%typ == "warm_annual" .or. pldb(idp)%typ == "cold_annual" .or.  &
             pldb(idp)%typ == "warm_annual_tuber" .or. pldb(idp)%typ == "cold_annual_tuber") then
        pcom(j)%plg(ipl)%root_dep = 2.5 * pcom(j)%plcur(ipl)%phuacc * 1000. * pldb(idp)%rdmx
      else
        pcom(j)%plg(ipl)%root_dep = 1000. * pldb(idp)%rdmx * (1. - exp(- pldb(idp)%rt_depco *      &
                                                           float(pcom(j)%plcur(ipl)%curyr_mat)))
      end if
```

The result is limited to the plant maximum and the soil depth, with a floor of 25.4 mm. [pl_root_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L34-L36):

```fortran
      plt_zmx = 1000. * pldb(idp)%rdmx
      pcom(j)%plg(ipl)%root_dep = amin1 (pcom(j)%plg(ipl)%root_dep, plt_zmx, soil(j)%zmx)
      if (pcom(j)%plg(ipl)%root_dep < 25.4) pcom(j)%plg(ipl)%root_dep = 25.4
```

The soil depth is [set from the deepest layer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L127), which replaces the [dp_tot](../../../../introduction-1/soils/soils.sol/dp_tot.md) value read from the soils file.

**Root fraction of perennials.** [pl_root_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L42-L48):

```fortran
        if (pldb(idp)%mat_yrs > 0) then
          rto = float (pcom(j)%plcur(ipl)%curyr_mat) / float (pldb(idp)%mat_yrs)
          if (rto < 0.2) then
            pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr1 - (pldb(idp)%rsr1 - pldb(idp)%rsr2) * rto / .2
          else
            pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr2
          end if
```

**Root fraction of other plants.** [pl_root_gro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L54-L55):

```fortran
        phumax = amin1 (1., pcom(j)%plcur(ipl)%phuacc)
        pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr1 - (pldb(idp)%rsr1 - pldb(idp)%rsr2) * phumax
```

The root fraction is a target: new biomass [goes to roots first](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L71-L76) while the roots are below it. The depth is then used to [divide the roots among the soil layers](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L58).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Perennial roots stop short of the maximum:** Plant age is never greater than the years to full development ([`time_control.f90#L349-L351`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L349-L351)), so a perennial's roots stop deepening at that age, short of the species maximum. With 2 years to full development and a coefficient of 0.4, as for some grasses in the example databases, they reach 55% of it. This may not be intended (from source reading).

</details>

### Changes from SWAT 2009

- The root fractions at emergence and maturity can differ between species.
- Perennial root fraction and root depth change with plant age.
- The starting depth is 25.4 mm instead of 10 mm.
- The soil depth limit is always the bottom of the deepest layer.

### Related literature

- Jones, C.A. 1985. C-4 grasses and cereals. John Wiley & Sons, Inc., New York. 419 pp.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.3, Equations 5:2.1.21–5:2.1.24, pp. 324–325. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=350)
