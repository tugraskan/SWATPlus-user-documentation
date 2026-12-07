# Floodplain Exchange

When water rises above the banks, it can spread over the floodplain, deposit sediment, and fill nearby wetlands. The model represents two parts of this process. Before routing, an estimated flood peak determines how much incoming water is available for overbank exchange. After each routed release, the remaining reach storage determines how much water stays above the banks. Water detained in the reach's floodplain compartment can contribute to later downstream flow. Water diverted into a linked wetland becomes part of that wetland's balance.

#### Overbank flow and wetland filling

The overbank fraction increases gradually with estimated peak discharge. An effective bankfull discharge sets the scale of the transition.

$$
f_{\text{ob}} = \min\left(1,\;\max\left(0,\;\frac{0.8\,Q_{\text{peak}}^3}{Q_{\text{peak}}^3+Q_{\text{bf}}^3}\right)\right)
$$

where $f_{\text{ob}}$ is the dimensionless overbank fraction, $Q_{\text{peak}}$ is the [estimated daily peak inflow rate](flow-rate-and-velocity.md) (m³/s), and $Q_{\text{bf}}$ is the bankfull rating-curve discharge times a dimensionless bankfull multiplier (m³/s).

At a peak equal to the effective bankfull discharge, the fraction is 0.4. For positive bankfull discharge, it approaches 0.8 at very large peaks. The calculation can therefore activate below the effective bankfull discharge. SWAT+ carries out overbank deposition and wetland filling only when the fraction exceeds 0.05.

$$
V_{\text{ob}} = f_{\text{ob}} V_{\text{in}}
$$

where $V_{\text{ob}}$ is the daily overbank water volume available for exchange (m³), $f_{\text{ob}}$ is the dimensionless overbank fraction, and $V_{\text{in}}$ is daily reach inflow including direct rain on the channel (m³). The peak used to determine the fraction comes from the inflow before channel rain is added.

Suspended sediment can settle while water spreads over the floodplain. A larger area exposes more of the overbank flow to settling, while a larger water volume per unit area reduces the fraction that settles. The daily trapping relation is

$$
\eta = 1 - \exp\!\left(-\frac{w_{\text{s}} A_{\text{fp}}\Delta t}{V_{\text{ob}}}\right)
$$

where $\eta$ is the dimensionless sediment trapping efficiency, $w_{\text{s}}$ is an implicit settling velocity of 1 m/day, $A_{\text{fp}}$ is the area of a strip five bankfull widths wide along the reach (m²), $\Delta t$ is one day, and $V_{\text{ob}}$ is the daily overbank water volume (m³).

The fraction of the incoming sediment load deposited on the floodplain is the overbank fraction times the trapping efficiency. Associated particulate nitrogen and phosphorus can also settle. The deposition step removes sediment and particulate nutrients from the inflow while leaving its water volume available for exchange.

The model allocates overbank water to linked wetlands in order. In the usual case, each receiving wetland has room below its emergency storage volume. Filling is then limited by that available room and the overbank water remaining. The diverted volume carries a proportional share of the sediment and nutrients still in the reach inflow. Undiverted water continues to the reach routing calculation.

#### Floodplain storage after routing

At the end of a routing substep, the main channel holds the remainder up to its bankfull storage volume. Any excess stays in the floodplain compartment.

$$
V_{\text{fp}} = \max(0,\; V_{\text{rem}} - V_{\text{bf}})
$$

where $V_{\text{fp}}$ is floodplain storage (m³), $V_{\text{rem}}$ is the combined reach storage left after the substep's outflow (m³), and $V_{\text{bf}}$ is the bankfull channel storage volume (m³).

The volume split uses the geometry-based bankfull storage. The multiplier on bankfull discharge controls the pre-routing overbank fraction. Water stored on the floodplain is included in the next routing step's combined storage, including across days.

### Source Code Implementation

#### Peak-driven overbank exchange

[`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L138) computes the peak before adding direct rain, then uses the rain-inclusive inflow to compute `flovol_ob` when `fr_ob > 0.05`. The cubic expression overwrites the earlier `fr_ob` branches and replaces the preliminary logistic volume within the active exchange block. Effective bankfull discharge is `sd_ch(ich)%bankfull_flo * ch_rcurv(ich)%elev(2)%flo_rate`. If the effective bankfull discharge is zero, the preliminary `peakrate / bf_flow` divides by zero before the cubic expression is evaluated. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L93-L107) explicitly sets a bankfull multiplier at or below `1.e-6` to zero.

[`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L139-L168) counts an overbank day and computes `fp_m2 = 5. * chw * chl * 1000.`, converting reach length from km to m. The effective trapping efficiency is `1. - exp(-fp_m2 / flovol_ob)`. The prior calculation with `fp_inun_days` is overwritten. Deposition removes sediment, organic nitrogen, and sediment-bound phosphorus from `ht1`. Nitrate and soluble phosphorus deposition are set to zero. With gridded groundwater enabled, the same overbank branch calls [`gwflow_floodplain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L43-L103) to exchange water between connected cells and main-channel storage if the floodplain groundwater option is active and its connection data are loaded.

#### Wetland links and filling

[`proc_cha.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_cha.f90#L40-L45) calls [`overbank_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L27-L74) to read channel records from the channel–surface link file and [`sd_channel_surf_link.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L17-L68) to expand each record into an HRU list. Direct `hru` entries use the supplied HRU numbers. For `ru` entries, the code uses routing-unit element numbers as HRU numbers. [`ru_read_elements.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_read_elements.f90#L131-L147) shows that element numbers index `ru_elem` and can differ from the HRU numbers stored there. When the configured filename differs from `null`, the reader attempts to open it even if the existence check fails. The expansion also calculates HRU area fractions. The fill loop uses list order and the available volume, with no area weighting.

[`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L129-L145) uses emergency depth times total HRU area for `wet_ob%evol`, with a possible increase for a configured paddy weir. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) subtracts each raw emergency storage deficit from the remaining overbank volume, reduces the fill if the overbank allowance runs out, and transfers water only if `surf_stor > 0`, the fill is positive, and the transfer fraction exceeds `1.e-6`. The transfer fraction is capped at one and is applied to the current `ht1`, so the transferred volume carries its share of the remaining modeled sediment and nutrients. The same fraction reduces `tsin`. The loop does not floor the deficit at zero before updating the allowance, so an already overfilled wetland can increase the volume available for subsequent recipients. A link that fails the surface-storage test can still consume allowance because that test is evaluated after the subtraction. If a transfer exhausts the current inflow, subsequent fill and erosion calculations can divide by zero in [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L193-L247).

[`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L163-L186) performs the separate storage split using `elev(2)%vol_ch`. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L192-L227) applies the bed loss and evaporation to the in-channel portion and carries forward the sum of the two compartments.

| Input | How SWAT+ uses it |
| --- | --- |
| [`bankfull_flo`](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) | Multiplies the bankfull rating-curve discharge in the overbank fraction. Initialization replaces values at or below `1.e-6` with zero. |
| [`fps`](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) | Controls perimeter, area, and top width at the overbank rating points, subject to the initialization cap and fallback. |
| [`fpn`](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) | Supplies the roughness used for the compound section at the two overbank rating points. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Sets the width scale for deposition and helps define the bankfull storage geometry. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Scales the floodplain deposition area and rating-curve storage. |
| [`fp_inun_days`](../../../introduction-1/channels/sed_nut.cha/fp_inun_days.md) | Read by a preliminary trapping calculation. Its result is overwritten before deposition. |
| [`chan-surf.lin`](../../../introduction-1/connectivity/chan_surf.lin.md) | Lists the HRUs or routing units supplying the ordered list of potential wetland recipients. |
| [`dp_es`](../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Sets baseline emergency storage as depth times total HRU area. The weir branch can increase the ceiling. |

### Changes from SWAT 2009

SWAT 2009 used a compound cross section to represent flow above bankfull and a fixed floodplain side slope. SWAT+ builds overbank rating points using a floodplain side-slope input and separate floodplain roughness. It also uses a peak-driven overbank fraction to estimate sediment deposition and route incoming water to linked wetlands, alongside a storage split after routing.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, section 7:1.1. The earlier compound channel geometry. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=459)
- Ellis, R. J. (2018). *Dynamic SedNet Component Model Reference Guide: Update 2017*, sections 5.1.2 and 5.3.2. Background for the settling-based floodplain trapping approach and associated particulate nutrient deposition. [Queensland Government reference guide](https://www.publications.qld.gov.au/dataset/dynamic-sednet-reference-guide/resource/99660005-afff-4b56-9639-6a9336332eec)
