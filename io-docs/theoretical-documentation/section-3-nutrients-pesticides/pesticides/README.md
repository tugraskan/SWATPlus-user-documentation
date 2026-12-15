# Pesticides

One of the primary purposes of tillage and harvesting practices in early farming systems was to remove as much plant residue from the field as possible so that pests had no food source to sustain them until the next growing season. As research linked erosion to lack of soil cover, farmers began to perform fewer tillage operations and altered harvesting methods to leave more residue. As mechanical methods of pest control were minimized or eliminated, chemical methods of pest control began to assume a key role in the management of unwanted organisms.

Pesticides are toxic by design, and there is a natural concern about the impact of their presence in the environment on human health and environmental quality. The fate and transport of a pesticide are governed by properties such as solubility in water, volatility and ease of degradation. The algorithms in SWAT+ used to model pesticide movement and fate are adapted from GLEAMS (Leonard et al., 1987).

Pesticide may be aerially applied to an HRU with some fraction intercepted by plant foliage and some fraction reaching the soil. Pesticide may also be incorporated into the soil through tillage. SWAT+ monitors pesticide amounts on the foliage of each plant growing in the HRU and in every soil layer. Figure 3:3-1 shows the potential pathways and processes simulated in SWAT+.

![](../../../.gitbook/assets/pest1.jpg)

Several pesticides can be simulated at once. Each is tracked as a separate mass (kg/ha) on the foliage of each plant and in each soil layer. A parent pesticide can also generate daughter pesticides (metabolites). A metabolite is itself one of the simulated pesticides, so it has its own foliar and soil mass, its own half-life and its own transport and wash-off behavior.

Each day the pesticide processes act in the following order within the land-phase calculations: [wash-off](wash-off.md) from foliage onto the soil surface, uptake by plants, [degradation](degradation.md) on foliage and in the soil layers, [leaching](leaching.md) through the soil profile, and transport with surface runoff and sediment (Section 4, [Pesticide Transport](../../section-4-erosion/pesticide-transport/README.md)). At the end of the day the layer masses are added to give the total pesticide mass in the soil profile.

### Source Code Implementation

**Classification: overview page.** It owns no numbered equation. It owns the declaration of the pesticide mass pools and the end-of-day summation of those pools. The processes themselves are documented on their own pages: [wash-off](wash-off.md), [degradation](degradation.md) and [leaching](leaching.md).

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Foliar and soil pesticide mass pools | Direct. Pesticide mass is a field of the generic constituent mass type, which the soil layers and the plants each carry. |
| Initial pesticide mass | Direct. [`pesticide_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_init.f90#L58-L75) sets the initial soil mass in each layer from the initial soil concentration, bulk density and layer thickness (mg/kg converted to kg/ha). It splits the initial foliar mass among the plants in proportion to their leaf area index. |
| Daily order of processes | Direct. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L511-L527) calls wash-off, uptake, degradation, leaching, and the runoff and sediment routines in this order. |
| Total pesticide in the soil profile | Direct. The soil total is the sum over the layers. The reported foliar value is overwritten for each plant in turn, so for an HRU with more than one plant only the last plant is reported. |

The mass pools are declared as follows. The mass of pesticide $k$ on plant $ipl$ is `cs_pl(j)%pl_on(ipl)%pest(k)` and in soil layer $ly$ is `cs_soil(j)%ly(ly)%pest(k)`:

[constituent_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constituent_mass_module.f90#L99-L111)

```fortran
      type soil_constituent_mass
        type (constituent_mass), dimension (:), allocatable :: ly
      end type soil_constituent_mass
      type (soil_constituent_mass), dimension (:), allocatable :: cs_soil

      ! plant constituent mass - dimensioned by hru
      type plant_constituent_mass
        type (constituent_mass), dimension (:), allocatable :: pl_in    !constituent in plant
        type (constituent_mass), dimension (:), allocatable :: pl_on    !constituent on plant
        type (constituent_mass), dimension (:), allocatable :: pl_up    !constituent uptake by plant
      end type plant_constituent_mass

      type (plant_constituent_mass), dimension (:), allocatable :: cs_pl
```

The end-of-day totals are formed in [`pest_soil_tot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_soil_tot.f90#L24-L33):

```fortran
      do k = 1, cs_db%num_pests
        do ipl = 1, pcom(j)%npl
          hpestb_d(j)%pest(k)%plant = cs_pl(j)%pl_on(ipl)%pest(k)
          hpestb_d(j)%pest(k)%in_plant = cs_pl(j)%pl_in(ipl)%pest(k)
        end do
        hpestb_d(j)%pest(k)%soil = 0.
        do ly = 1, soil(j)%nly
          hpestb_d(j)%pest(k)%soil = hpestb_d(j)%pest(k)%soil + cs_soil(j)%ly(ly)%pest(k)
        end do
      end do
```

The plant loop assigns instead of accumulating, so the output values `plant` and `in_plant` equal the last plant's mass, not the sum over plants. This affects only the printed daily totals; the simulated masses in `cs_pl` are unchanged.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Number of simulated pesticides | `cs_db%num_pests` | Pesticides selected for the simulation; each is matched to a row of the [pesticide database](../../../introduction-1/databases/pesticide.pes/README.md) |
| Pesticide on foliage of plant $ipl$ (kg/ha) | `cs_pl(j)%pl_on(ipl)%pest(k)` | Initialized from the initial plant concentration, updated by application, wash-off, uptake and [degradation](degradation.md) |
| Pesticide in soil layer $ly$ (kg/ha) | `cs_soil(j)%ly(ly)%pest(k)` | Initialized from the initial soil concentration, updated by application, tillage mixing, [degradation](degradation.md) and [leaching](leaching.md) |
| Total pesticide in the profile (kg/ha) | `hpestb_d(j)%pest(k)%soil` | Sum of the layer masses, calculated daily |
| Reported foliar pesticide (kg/ha) | `hpestb_d(j)%pest(k)%plant` | Last plant's `pl_on` mass, see above |

### Related literature

Leonard et al. (1987) describe the GLEAMS pesticide submodel from which the SWAT+ foliar and soil pesticide balance is adapted. Leonard and Wauchope (1980) describe the earlier CREAMS pesticide submodel.

### Changes from SWAT 2009

SWAT 2009 tracked the pesticide on foliage as a single HRU-wide pool. SWAT+ tracks it separately for each plant in the HRU. SWAT+ also allows parent pesticides to form daughter pesticides, which are simulated as additional pesticides.
