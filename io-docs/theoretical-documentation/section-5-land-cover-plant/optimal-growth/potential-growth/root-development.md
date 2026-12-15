# Root Development

The proportion of total plant biomass partitioned to roots typically declines from $30\text{–}50\%$ in seedlings to $5\text{–}20\%$ in mature plants (Jones, 1985). SWAT+ interpolates root biomass fraction linearly across thermal time from an emergence ratio $fr_{\text{root,1}}$ (default $0.40$) to a maturity ratio $fr_{\text{root,2}}$ (default $0.20$, overridden to $0.70$ for tuber crops):

$$fr_{\text{root}} = fr_{\text{root,1}} - \left(fr_{\text{root,1}} - fr_{\text{root,2}}\right)\,fr_{\text{PHU}} \qquad \text{5:2.1.21}$$

where $fr_{\text{root}}$ is the fraction of total biomass partitioned to roots and $fr_{\text{PHU}}$ is the accumulated heat unit fraction (capped at $1.0$). For perennials, SWAT+ instead interpolates $fr_{\text{root}}$ over stand age relative to $0.2\,yr_{\text{fulldev}}$.

Root depth development differs by life form. In SWAT 2009, perennials maintained constant maximum soil rooting depth (Equation 5:2.1.22):

$$z_{\text{root}} = z_{\text{root,mx}} \qquad \text{5:2.1.22}$$

In SWAT+, perennials and trees expand rooting depth asymptotically with stand age toward $z_{\text{root,mx}}$ ($\text{mm}$), while annuals expand linearly until reaching $z_{\text{root,mx}}$ at $fr_{\text{PHU}} = 0.40$ (Equations 5:2.1.23–5:2.1.24), subject to a $25.4\,\text{mm}$ minimum floor:

$$z_{\text{root}} = 2.5\,fr_{\text{PHU}}\,z_{\text{root,mx}} \qquad \text{if } fr_{\text{PHU}} \le 0.40 \qquad \text{5:2.1.23}$$

$$z_{\text{root}} = z_{\text{root,mx}} \qquad \text{if } fr_{\text{PHU}} > 0.40 \qquad \text{5:2.1.24}$$

where $z_{\text{root}}$ is daily rooting depth ($\text{mm}$) and $z_{\text{root,mx}}$ is the shallower of plant maximum rooting depth and soil profile maximum depth ($\text{mm}$).

### Source Code Implementation

**Classification: Modified implementation (generalized `rsr1`/`rsr2` with tuber `0.7` override; age-based perennial `root_dep`).**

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

Table: SWAT+ input variables that pertain to root development.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{root,1}}$, $fr_{\text{root,2}}$ | `pldb(idp)%rsr1`, `pldb(idp)%rsr2` | [rt\_st\_beg](../../../../introduction-1/databases/plants.plt/rt_st_beg.md), [rt\_st\_end](../../../../introduction-1/databases/plants.plt/rt_st_end.md) in `plants.plt` |
| Perennial root depth coefficient | `pldb(idp)%rt_depco` | [rt\_depco](../../../../introduction-1/databases/plants.plt/rt_depco.md) in `plants.plt` |
| Plant max rooting depth (m -> mm) | `pldb(idp)%rdmx` | Plant max rooting depth in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| Soil profile max rooting depth (mm) | `soil(j)%zmx` | [dp\_tot](../../../../introduction-1/soils/soils.sol/dp_tot.md) in `soils.sol` |
| $z_{\text{root}}$ (mm), $fr_{\text{root}}$ | `pcom(j)%plg(ipl)%root_dep`, `%root_frac` | Computed daily in `pl_root_gro` |

### Related literature

Root-to-shoot biomass partitioning bounds follow Jones (1985) and Neitsch et al. (2011).

### Changes from SWAT 2009

- Parameterizes root biomass endpoints via `rsr1`/`rsr2` (forcing `rsr2 = 0.7` for tubers) instead of fixed `0.40`/`0.20`, and interpolates perennial root fraction over `0.2 * mat_yrs`.
- Computes perennial rooting depth exponentially with stand age (`1000 * rdmx * (1 - exp(-rt_depco * curyr_mat))`) rather than constant maximum soil depth, and caps `root_dep` explicitly at `min(1000 * rdmx, soil%zmx)` (floored at `25.4` mm rather than `10.0` mm).
