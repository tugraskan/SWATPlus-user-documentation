# Pesticide In The Sediment

Pesticide in the sediment layer underlying a water body is increased through addition of mass by settling and diffusion from the water. The amount of pesticide in the sediment layer is reduced through removal by degradation, resuspension, diffusion into the overlying water, and burial.

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` couples the benthic sediment pool `res_benthic(jres)%pest(ipst)` to water-column settling, resuspension, diffusion, decay, and burial using `sediment.res` and `pesticide.pes` parameters).**

[reservoir_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90) declares the reservoir sediment organic carbon (`carbon`) and bulk density (`bd`) fields in `sediment.res` used to compute benthic partitioning and diffusive mixing:

[reservoir_data_module.f90#L102-L103](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L102-L103)

```fortran
        real :: carbon = 0.         !%          |organic carbon in suspended and benthic sediment
        real :: bd = 0.             !t/m^3      |bulk density of benthic sediment
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Benthic pesticide store | `res_benthic(jres)%pest(ipst)` (`mg pst`) | Initialized in `res_initial`, updated sequentially in `res_pest` |
| Sediment properties | `res_sed(jsed)%carbon`, `%bd` | [sediment.res](../../../../introduction-1/reservoirs/sediment.res/README.md) |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
