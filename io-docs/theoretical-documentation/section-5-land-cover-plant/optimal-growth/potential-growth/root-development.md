# Root Development

The proportion of total plant biomass partitioned to roots typically declines from $30\text{–}50\%$ in seedlings to $5\text{–}20\%$ in mature plants (Jones, 1985). SWAT+ interpolates root biomass fraction linearly across thermal time from an emergence ratio $fr_{\text{root,1}}$ (default $0.40$) to a maturity ratio $fr_{\text{root,2}}$ (default $0.20$, overridden to $0.70$ for tuber crops):

$$
fr_{\text{root}} = fr_{\text{root,1}} - \left(fr_{\text{root,1}} - fr_{\text{root,2}}\right)\,fr_{\text{PHU}} \qquad \text{5:2.1.22}
$$

where:

- $fr_{\text{root}}$ is the fraction of total biomass partitioned to roots on a given day (dimensionless).
- $fr_{\text{root,1}}$ is the root fraction at emergence (dimensionless).
- $fr_{\text{root,2}}$ is the root fraction at maturity (dimensionless).
- $fr_{\text{PHU}}$ is the accumulated heat unit fraction.

For perennials, SWAT+ interpolates over stand age instead, reaching the final ratio at one fifth of the years to maturity:

$$
fr_{\text{root}} = fr_{\text{root,1}} - \left(fr_{\text{root,1}} - fr_{\text{root,2}}\right)\,\frac{yr_{\text{cur}}}{0.2\,yr_{\text{fulldev}}} \qquad \text{when } \frac{yr_{\text{cur}}}{yr_{\text{fulldev}}} < 0.2 \qquad \text{5:2.1.23}
$$

where:

- $fr_{\text{root}}$ is the fraction of total biomass partitioned to roots on a given day (dimensionless).
- $fr_{\text{root,1}}$ is the root fraction at emergence (dimensionless).
- $fr_{\text{root,2}}$ is the root fraction at maturity (dimensionless).
- $yr_{\text{cur}}$ is the age of the stand (years).
- $yr_{\text{fulldev}}$ is the number of years to full development (years).

An older stand keeps the ratio $fr_{\text{root,2}}$.

Root depth also develops differently by life form. Annuals extend their roots linearly and reach the maximum depth at 40% of the potential heat units:

$$
z_{\text{root}} = 2.5\,fr_{\text{PHU}}\,z_{\text{root,mx}} \qquad \text{if } fr_{\text{PHU}} \le 0.40 \qquad \text{5:2.1.24}
$$

where:

- $z_{\text{root}}$ is the depth of root development in the soil (mm).
- $fr_{\text{PHU}}$ is the accumulated heat unit fraction.
- $z_{\text{root,mx}}$ is the maximum rooting depth of the plant (mm).

$$
z_{\text{root}} = z_{\text{root,mx}} \qquad \text{if } fr_{\text{PHU}} > 0.40 \qquad \text{5:2.1.25}
$$

where:

- $z_{\text{root}}$ is the depth of root development in the soil (mm).
- $z_{\text{root,mx}}$ is the maximum rooting depth of the plant (mm).
- $fr_{\text{PHU}}$ is the accumulated heat unit fraction.

Perennials and trees approach the maximum depth exponentially with stand age:

$$
z_{\text{root}} = z_{\text{root,mx}}\,\left[1 - \exp\!\left(-c_{\text{root}}\,yr_{\text{cur}}\right)\right] \qquad \text{5:2.1.26}
$$

where:

- $z_{\text{root}}$ is the depth of root development in the soil (mm).
- $z_{\text{root,mx}}$ is the maximum rooting depth of the plant (mm).
- $c_{\text{root}}$ is the root depth growth coefficient ($\text{year}^{-1}$).
- $yr_{\text{cur}}$ is the age of the stand (years).

In every case, roots cannot grow deeper than the soil profile.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.1.22 Root fraction of annuals | $fr_{\text{root}} = fr_{\text{root,1}} - \left(fr_{\text{root,1}} - fr_{\text{root,2}}\right)\,fr_{\text{PHU}}$ | **Generalized in `pl_root_gro`**: endpoints are inputs, and `phuacc` is limited to `1.` |
| 5:2.1.23 Root fraction of perennials | $fr_{\text{root}} = fr_{\text{root,1}} - \left(fr_{\text{root,1}} - fr_{\text{root,2}}\right)\,\frac{yr_{\text{cur}}}{0.2\,yr_{\text{fulldev}}} \qquad \text{when } \frac{yr_{\text{cur}}}{yr_{\text{fulldev}}} < 0.2$ | **Added in `pl_root_gro`**; uses `rsr2` directly when `mat_yrs` is 0 |
| 5:2.1.24 Root depth of annuals before full depth | $z_{\text{root}} = 2.5\,fr_{\text{PHU}}\,z_{\text{root,mx}} \qquad \text{if } fr_{\text{PHU}} \le 0.40$ | **Exact match in `pl_root_gro`** |
| 5:2.1.25 Root depth of annuals at full depth | $z_{\text{root}} = z_{\text{root,mx}} \qquad \text{if } fr_{\text{PHU}} > 0.40$ | **Implemented as a limit in `pl_root_gro`**: `amin1(root_dep, plt_zmx, soil(j)%zmx)` |
| 5:2.1.26 Root depth of perennials | $z_{\text{root}} = z_{\text{root,mx}}\,\left[1 - \exp\!\left(-c_{\text{root}}\,yr_{\text{cur}}\right)\right]$ | **Added in `pl_root_gro`**, with the same depth limits |

During plant parameter initialization, [`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L34-L36) enforces a maturity root-to-shoot ratio of `0.7` for warm and cold annual tuber crops (after defaulting `rsr1 = 0.4`, `rsr2 = 0.2`, `rt_depco = 0.2` where nonpositive):

```fortran
        if (pldb(ic)%typ == "warm_annual_tuber" .or. pldb(ic)%typ == "cold_annual_tuber") then
           pldb(ic)%rsr2 = 0.7
        end if
```

Daily rooting depth `root_dep`, root biomass fraction `root_frac`, and soil-layer root distribution call `pl_rootfr` execute in [`pl_root_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L22-L58):

```fortran
      if (pldb(idp)%typ == "warm_annual" .or. pldb(idp)%typ == "cold_annual" .or.  &
             pldb(idp)%typ == "warm_annual_tuber" .or. pldb(idp)%typ == "cold_annual_tuber") then
        pcom(j)%plg(ipl)%root_dep = 2.5 * pcom(j)%plcur(ipl)%phuacc * 1000. * pldb(idp)%rdmx
      else
        pcom(j)%plg(ipl)%root_dep = 1000. * pldb(idp)%rdmx * (1. - exp(- pldb(idp)%rt_depco *      &
                                                           float(pcom(j)%plcur(ipl)%curyr_mat)))
      end if
      !! the expression above reaches rdmx at phuacc = 0.4 and overshoots it
      !! 2.5-fold by maturity, so it must be capped by BOTH this plant's own
      !! maximum rooting depth and the soil profile depth. Capping on soil%zmx
      !! alone relied on mgt_plantop having lowered soil%zmx to the plant's
      !! rdmx, which made the limit cumulative across a rotation.
      plt_zmx = 1000. * pldb(idp)%rdmx
      pcom(j)%plg(ipl)%root_dep = amin1 (pcom(j)%plg(ipl)%root_dep, plt_zmx, soil(j)%zmx)
      if (pcom(j)%plg(ipl)%root_dep < 25.4) pcom(j)%plg(ipl)%root_dep = 25.4

      !! calculate total root mass
      if (pldb(idp)%typ == "perennial") then

        !! assume tree reaches final root:shoot ratio at 0.2 * years to maturity
        if (pldb(idp)%mat_yrs > 0) then
          rto = float (pcom(j)%plcur(ipl)%curyr_mat) / float (pldb(idp)%mat_yrs)
          if (rto < 0.2) then
            pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr1 - (pldb(idp)%rsr1 - pldb(idp)%rsr2) * rto / .2
          else
            pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr2
          end if
        else
          pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr2
        end if
      else    !!annuals
        !! calculate fraction of total biomass that is in the roots for annuals
        phumax = amin1 (1., pcom(j)%plcur(ipl)%phuacc)
        pcom(j)%plg(ipl)%root_frac = pldb(idp)%rsr1 - (pldb(idp)%rsr1 - pldb(idp)%rsr2) * phumax
      end if

      call pl_rootfr(j)
```

Other inputs and state used here: soil profile max rooting depth (mm), held in `soil(j)%zmx` ([dp\_tot](../../../../introduction-1/soils/soils.sol/dp_tot.md) in `soils.sol`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{root,1}}$, $fr_{\text{root,2}}$ | `pldb(idp)%rsr1`, `pldb(idp)%rsr2` | [rt\_st\_beg](../../../../introduction-1/databases/plants.plt/rt_st_beg.md), [rt\_st\_end](../../../../introduction-1/databases/plants.plt/rt_st_end.md) in `plants.plt` |
| $z_{\text{root}}$ (mm), $fr_{\text{root}}$ | `pcom(j)%plg(ipl)%root_dep`, `%root_frac` | Computed daily in `pl_root_gro` |
| $c_{\text{root}}$ | `pldb(idp)%rt_depco` | [rt\_depco](../../../../introduction-1/databases/plants.plt/rt_depco.md) in `plants.plt` (`0.2` when not positive) |
| $z_{\text{root,mx}}$ (mm) | `1000. * pldb(idp)%rdmx` | Maximum rooting depth in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md), converted from meters |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | See [Heat Units](../../growth-cycle/heat-units/README.md) |
| $yr_{\text{cur}}$, $yr_{\text{fulldev}}$ | `pcom(j)%plcur(ipl)%curyr_mat`, `pldb(idp)%mat_yrs` | Stand age; [yrs\_mat](../../../../introduction-1/databases/plants.plt/yrs_mat.md) in `plants.plt` |

### Changes from SWAT 2009

- Parameterizes root biomass endpoints via `rsr1`/`rsr2` (forcing `rsr2 = 0.7` for tubers) instead of fixed `0.40`/`0.20`, and interpolates perennial root fraction over `0.2 * mat_yrs`.
- Perennial roots no longer start at the maximum depth (SWAT 2009 equation 5:2.1.22). SWAT+ computes perennial rooting depth exponentially with stand age (`1000 * rdmx * (1 - exp(-rt_depco * curyr_mat))`) rather than constant maximum soil depth, and caps `root_dep` explicitly at `min(1000 * rdmx, soil%zmx)` (floored at `25.4` mm rather than `10.0` mm).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.1.3, Eqs. 5:2.1.21–5:2.1.24 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Jones, C.A. 1985. C-4 grasses and cereals. John Wiley & Sons, Inc., New York. 419 pp.
