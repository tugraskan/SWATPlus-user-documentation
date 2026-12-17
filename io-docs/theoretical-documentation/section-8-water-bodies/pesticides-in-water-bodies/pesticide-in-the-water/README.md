# Pesticide In The Water

Pesticide in a well-mixed water body is increased through addition of mass in inflow, resuspension and diffusion from the sediment layer. The amount of pesticide in a well-mixed water body is reduced through removal in outflow, degradation, volatilization, settling and diffusion into the underlying sediment.

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` executes water-column partitioning, decay, daughter generation, volatilization, settling, resuspension, diffusion, and outflow sequentially over `tpest1` when `res(jres)%flo > 1.` m^3).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) declares the water-column state variables (`tpest1`, `fd1`, `fp1`, `depth`, `solpesto`, `sorpesto`, and `sedmass_watervol`) alongside benthic sediment variables (`tpest2`, `fd2`, `fp2`):

[res_pest.f90#L16-L25](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L16-L25)

```fortran
      real :: tpest1 = 0.           !mg pst        |amount of pesticide in water
      real :: tpest2 = 0.           !mg pst        |amount of pesticide in benthic sediment
      real :: kd = 0.               !(mg/kg)/(mg/L) |koc * carbon
      real :: fd1 = 0.              !              |frac of soluble pesticide in water column
      real :: fd2 = 0.              !              |frac of sorbed pesticide in water column
      real :: fp1 = 0.              !              |frac of soluble pesticide in benthic column
      real :: fp2 = 0.              !              |frac of sorbed pesticide in benthic column
      real :: depth = 0.            !              |average depth of reservoir
      real :: solpesto = 0.         !mg pst        |soluble pesticide transported out of reservoir
      real :: sorpesto = 0.         !mg pst        |sorbed pesticide transported out of reservoir
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Water-column pool `tpest1` | Inflow + stored `res_water` | Updated sequentially across each flux in `res_pest` |
| Mean reservoir depth | `depth` (`m`) | `res(jres)%flo / (res_wat_d(jres)%area_ha * 10000.)` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
