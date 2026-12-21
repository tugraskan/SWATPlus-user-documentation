# Impoundment Water Routing

Water routing through an impoundment follows conservation of volume. Over a day, storage rises if water entering exceeds water leaving. When outflow is restricted while inflow is high, the impoundment fills and can release that stored water after the inflow recedes.

$$
\Delta V = V_{\text{gain}} - V_{\text{loss}}
$$

where:

- $\Delta V$ is end-of-day storage minus beginning-of-day storage ($\text{m}^3$).
- $V_{\text{gain}}$ is the total volume added during the day ($\text{m}^3$).
- $V_{\text{loss}}$ is the total volume removed during the day ($\text{m}^3$).

Routed inflow and direct rainfall add water. Evaporation and outlet discharge remove it. Bed exchange can be a loss or a gain, depending on the groundwater level and how the impoundment is connected to the subsurface. A water-supply withdrawal reduces reservoir storage, while applied irrigation adds water to a receiving field impoundment.

- [Reservoirs](reservoirs/README.md) gives the network-reservoir balance in equation 8:1.1.1. Spillway elevations define storage thresholds, and a release rule determines the requested downstream discharge.
- [Ponds, Wetlands, and Paddies](ponds-wetlands/README.md) gives the local impoundment balance in equation 8:1.2.1. Soil permeability and storage constrain infiltration, and the outlet determines how much surface water leaves the field.

### Changes from SWAT 2009

SWAT 2009 described four reservoir release methods and separate pond and wetland rules. SWAT+ uses configurable release actions for its reservoir decision-table path and for non-paddy wetlands. It also provides an alternate reservoir condition-table path and a scheduled weir path for rice paddies. The water balance still accounts for the same basic gains and losses, but HRU soil routing now receives infiltration from the ponded store.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Chapter 8:1 gives the original reservoir and local impoundment water balances and release methods. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=543)
