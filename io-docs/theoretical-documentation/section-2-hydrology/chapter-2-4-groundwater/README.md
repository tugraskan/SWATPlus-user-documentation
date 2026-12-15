# Chapter 2:4 Groundwater

Groundwater is water in the saturated zone of earth materials under positive pressure (greater than atmospheric pressure), whereas water in the overlying unsaturated soil profile is held at negative pressure by matric suction. The water table is the surface at which pore-water pressure equals atmospheric pressure. Water enters groundwater storage primarily by percolation past the bottom of the soil profile and by seepage from overlying surface-water or aquifer objects, and leaves primarily by baseflow discharge to streams, deeper seepage, capillary rise and deep-rooted plant uptake (revap), and groundwater pumping.

SWAT+ provides two groundwater representations: an object-based aquifer pathway (the focus of this chapter) and an optional spatially distributed gridded groundwater module.

* [Groundwater systems](2-4.1-groundwater-systems.md)
* [Aquifer water balance](2-4.2-shallow-aquifer/README.md)
* [Deeper aquifers](2-4.3-deep-aquifer.md)

### Source Code Implementation

#### Key configuration files and switches

| Input | How SWAT+ uses it |
| --- | --- |
| [gwflow in codes.bsn](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Selects whether the gridded groundwater module (`gwflow = 1`, when `chancell.gw` is present) runs instead of standard 1-D aquifer routing (`0`, or when `chancell.gw` is missing or empty, per [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_objs.f90#L46-L83)). |
| [aquifer.aqu](../../../introduction-1/aquifers/aquifer.aqu/README.md) | Supplies physical, hydraulic, threshold, and initial water-quality properties for each aquifer record. |
| [initial.aqu](../../../introduction-1/aquifers/initial.aqu/README.md) / [initial.aqu\_cs](../../../introduction-1/initialization/initial.aqu_cs/README.md) | `initial.aqu` is read as a legacy stub ([`aqu_read_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_read_init.f90#L32-L58)) with unused fields; active initial pesticide, pathogen, salt, and constituent pointers are read from `initial.aqu_cs` ([`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_read_init_cs.f90#L42-L148)). |
| [aquifer.con](../../../introduction-1/connectivity/README.md) | Defines downstream routing connections for total baseflow (`tot`) and deep seepage (`rhg`). |
| [aqu\_cha.lin](../../../introduction-1/connectivity/aqu_cha.lin.md) | Optionally distributes an aquifer's daily baseflow across multiple linked channels according to `bf_max`. |
| [point\_of\_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md) | Registers an aquifer object (`typ = "aqu"`) as a groundwater pumping point of diversion. |

#### Daily object dispatch

In the main spatial-object loop of [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L293-L303), SWAT+ dispatches each groundwater object according to its object type:

```fortran
          case ("gwflow")   ! gwflow
            call gwflow_simulate
            do i_mfl = 1,sp_ob%gwflow
              icmd = icmd + 1
            enddo
            icmd = icmd - 1
            
          case ("aqu")   ! aquifer
            if (ob(icmd)%dfn_tot == 0) then   !1-D use old bf recession
              call aqu_1d_control
            end if
```

When `ob(icmd)%typ == "aqu"` and `ob(icmd)%dfn_tot == 0`, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L64-L136) executes the one-dimensional aquifer water balance described in this chapter.
