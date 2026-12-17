# Reaeration

Reaeration occurs by diffusion of oxygen from the atmosphere into the stream and by the mixing of water and air that occurs during turbulent flow.

### Source Code Implementation

**Classification: Implemented with modifications (`nutrients.cha` stores only the Fickian diffusion reaeration coefficient `rk2` (`air_rt`); dam and structure turbulent reaeration is not implemented in SWAT+).**

The channel nutrient data structure [channel_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90) parameterizes stream reaeration solely via Fickian diffusion coefficient `rk2` ([air\_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md)):

[channel_data_module.f90#L123](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L123)

```fortran
        real :: rk2 = 1.          ! 1/day or 1/hr   |reaeration rate in accordance with Fickian diffusion in reach at 20 deg C
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Fickian reaeration $\kappa_{2,20}$ (`1/day`) | `ch_nut(jnut)%rk2` | [air\_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md) in `nutrients.cha` |
| Turbulent structure reaeration | Not implemented | Absent from `ch_watqual4` and `sd_channel_control3` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
