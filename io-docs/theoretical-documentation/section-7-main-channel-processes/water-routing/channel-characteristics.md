# Channel Characteristics

The reach rating curve relates flow depth to flow area, wetted perimeter, water volume, flow rate and travel time. A trapezoidal channel represents flow up to bankfull. Above bankfull, floodplain geometry adds to the wetted cross section and storage.

* [Flow rate and velocity](flow-rate-and-velocity.md)

### Source Code Implementation

[sd_rating_curve](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L25-L62) builds points at and below bankfull from channel geometry. [sd_rating_curve](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L65-L88) adds two above-bankfull points at 1.2 and 2 times bankfull depth. Above-bankfull points store the bankfull channel volume plus a separate floodplain volume and use floodplain roughness for the rating-curve flow calculation.

See [Simplified channel hydraulic and sediment properties](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) for setup.
