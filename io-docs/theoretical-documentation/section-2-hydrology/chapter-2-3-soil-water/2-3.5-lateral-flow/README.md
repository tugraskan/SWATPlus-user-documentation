# 2:3.5 Lateral Flow

Lateral subsurface flow is downslope drainage within saturated soil layers above a less permeable boundary or along sloped hillslopes. When infiltrated water percolates vertically until encountering lower-permeability material, a saturated zone forms above the boundary and drains laterally toward the outlet.

SWAT+ simulates lateral flow using the kinematic storage model developed by Sloan et al. (1983) and summarized by Sloan and Moore (1984). The model applies mass continuity to a two-dimensional hillslope segment of permeable depth $D_{\text{perm}}$, slope length $L_{\text{hill}}$, and hillslope angle $\alpha_{\text{hill}}$ (Figure 2:3-3). Under the kinematic wave approximation, flow lines in the saturated zone are assumed parallel to the impermeable boundary and the hydraulic gradient equals the bed slope (Figure 2:3-4).

<figure><img src="../../../../.gitbook/assets/Figure2.3.3.png" alt="Cross-section schematic of a hillslope segment of permeable soil with length L_hill and thickness D_perm inclined at angle alpha_hill above a thick black impermeable soil layer"><figcaption><p>Figure 2:3-3: Conceptual representation of the hillslope segment.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/Figure2.3.4.png" alt="Cross-section of the kinematic storage hillslope segment showing a solid steady-state water table line and a dashed transient water table line sloping down to outlet saturated thickness H_o normal to the impermeable boundary"><figcaption><p>Figure 2:3-4: Behavior of the water table as assumed in the kinematic storage model.</p></figcaption></figure>

From Figure 2:3-4, the drainable volume of water stored in the saturated zone per unit area, $SW_{\text{ly,excess}}$, is related to the saturated thickness normal to the hillslope at the outlet, $H_o$ (expressed as a fraction of total thickness, $\text{mm mm}^{-1}$):

$$SW_{\text{ly,excess}} = \frac{1000 \, H_o \, \phi_d \, L_{\text{hill}}}{2} \qquad \text{2:3.5.1}$$

where:

* $SW_{\text{ly,excess}}$ is drainable layer water above field capacity (mm H2O),
* $H_o$ is saturated thickness normal to the hillslope at the outlet expressed as a fraction of total thickness ($\text{mm mm}^{-1}$),
* $\phi_d$ is drainable porosity ($\text{mm mm}^{-1}$),
* $L_{\text{hill}}$ is hillslope length ($\text{m}$), and
* $1000$ converts meters to millimeters.

Rearranging for $H_o$ gives:

$$H_o = \frac{2 \, SW_{\text{ly,excess}}}{1000 \, \phi_d \, L_{\text{hill}}} \qquad \text{2:3.5.2}$$

where:

* $H_o$ is saturated thickness normal to the hillslope at the outlet ($\text{mm mm}^{-1}$),
* $SW_{\text{ly,excess}}$ is drainable layer water above field capacity (mm H2O),
* $\phi_d$ is drainable porosity ($\text{mm mm}^{-1}$), and
* $L_{\text{hill}}$ is hillslope length ($\text{m}$).

Drainable porosity is the difference between total porosity and volumetric field capacity:

$$\phi_d = \phi_{\text{soil}} - \phi_{\text{fc}} \qquad \text{2:3.5.3}$$

where:

* $\phi_d$ is drainable porosity ($\text{mm mm}^{-1}$),
* $\phi_{\text{soil}}$ is total layer porosity ($\text{mm mm}^{-1}$), and
* $\phi_{\text{fc}}$ is volumetric field capacity ($\text{mm mm}^{-1}$).

Drainable water volume is defined when layer water exceeds field capacity:

$$SW_{\text{ly,excess}} = SW_{\text{ly}} - FC_{\text{ly}} \quad \text{if } SW_{\text{ly}} > FC_{\text{ly}} \qquad \text{2:3.5.4}$$

$$SW_{\text{ly,excess}} = 0 \quad \text{if } SW_{\text{ly}} \le FC_{\text{ly}} \qquad \text{2:3.5.5}$$

where:

* $SW_{\text{ly,excess}}$ is drainable layer water above field capacity (mm H2O),
* $SW_{\text{ly}}$ is current layer soil water above wilting point (mm H2O), and
* $FC_{\text{ly}}$ is layer water content at field capacity above wilting point (mm H2O).

Net daily lateral discharge at the hillslope outlet is $Q_{\text{lat}} = 24 \, H_o \, v_{\text{lat}}$ (mm H2O/d), where outlet flow velocity is $v_{\text{lat}} = K_{\text{sat}} \sin(\alpha_{\text{hill}}) \approx K_{\text{sat}} \tan(\alpha_{\text{hill}}) = K_{\text{sat}} \, slp$. Combining these relations with a dimensionless lateral-flow adjustment coefficient $c_{\text{lat}}$ gives:

$$Q_{\text{lat}} = 0.024 \, c_{\text{lat}} \left(\frac{2 \, SW_{\text{ly,excess}} \, K_{\text{sat}} \, slp}{\phi_d \, L_{\text{hill}}}\right) \qquad \text{2:3.5.6}$$

where:

* $Q_{\text{lat}}$ is potential daily lateral flow from a subsurface soil layer (mm H2O),
* $c_{\text{lat}}$ is the dimensionless lateral flow adjustment coefficient,
* $SW_{\text{ly,excess}}$ is drainable layer water above field capacity (mm H2O),
* $K_{\text{sat}}$ is layer saturated hydraulic conductivity ($\text{mm h}^{-1}$),
* $slp$ is average hillslope steepness ($\text{m m}^{-1}$),
* $\phi_d$ is drainable porosity ($\text{mm mm}^{-1}$), and
* $L_{\text{hill}}$ is lateral flow hillslope length ($\text{m}$).

In SWAT+, lateral flow is computed only for unfrozen subsurface layers below the surface 10 mm layer and cannot exceed $SW_{\text{ly,excess}}$ (nor leave total percolation plus lateral flow larger than $SW_{\text{ly,excess}}$). In larger HRUs or tile-drained fields, generated lateral flow may be delayed before entering the channel (see [lateral flow lag](2-3.5.1-lateral-flow-lag.md)).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Drainable layer volume | 2:3.5.1, 2:3.5.4 & 2:3.5.5 ($SW_{\text{ly,excess}}$) | **Exact match in `swr_percmain` / `swr_percmicro`** (`sw_excess = st - fc`; routine runs when `sw_excess > 1.e-5`) |
| Saturated thickness at outlet | 2:3.5.2 ($H_o$) | **Rearranged in `swr_percmicro`** (`ho = 2. * sw_excess / ((ul - fc) / thick)`, representing $1000\,L_{\text{hill}}H_o$ in mm) |
| Drainable porosity | 2:3.5.3 ($\phi_d$) | **Exact match** (`(ul - fc) / thick`, equivalent to $\phi_{\text{soil}} - \phi_{\text{fc}}$) |
| Daily subsurface lateral discharge | 2:3.5.6 ($Q_{\text{lat}}$) | **Exact match in `swr_percmicro`** for unfrozen layers `ly1 >= 2` (`0` for `ly1 == 1`), bounded to `[0, sw_excess]` and proportionally balanced with `sepday` |

#### Layer calculation and bounds

[`topohyd_init.f90#L37-L38`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L37-L38) enforces a `50.` m fallback if `lat_len < 1.e-6`. During daily soil routing, [`swr_percmicro.f90#L55-L58`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L55-L58) skips frozen layers (`tmp <= 0.`), and [`swr_percmicro.f90#L60-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L60-L73) sets `latlyr = 0.` for `ly1 == 1` and evaluates equation 2:3.5.6 for deeper layers using `ho`.

[`swr_percmicro.f90#L60-L73`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L60-L73):

```fortran
        !! COMPUTE LATERAL FLOW USING HILLSLOPE STORAGE METHOD
        if (soil(j)%phys(ly1)%ul - soil(j)%phys(ly1)%fc <= 0.) then
          ho = 0.
        else
          ho = 2. * sw_excess / ((soil(j)%phys(ly1)%ul - soil(j)%phys(ly1)%fc) / soil(j)%phys(ly1)%thick)
        end if
        if (ly1 == 1) then
          latlyr = 0.
        else
          latlyr = hru(j)%hyd%latq_co * ho * soil(j)%phys(ly1)%k * hru(j)%topo%slope / hru(j)%topo%lat_len * .024
        end if

      if (latlyr < 0.) latlyr = 0.
      if (latlyr > sw_excess) latlyr = sw_excess
```

If combined percolation and lateral flow exceed `sw_excess`, [`swr_percmicro.f90#L110-L114`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L110-L114) scales both proportionally (`ratio = sepday / (latlyr + sepday)`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Drainable water $SW_{\text{ly,excess}}, SW_{\text{ly}}, FC_{\text{ly}}$ | `sw_excess`, `st`, `fc` | Layer excess above field capacity in `swr_percmain` / `swr_percmicro` (mm) |
| Saturated thickness factor $H_o$ | `ho / (1000. * lat_len)` | `ho = 2. * sw_excess / ((ul - fc) / thick)` in `swr_percmicro` (dimensionless; `ho` in mm) |
| Drainable porosity $\phi_d$ ($\phi_{\text{soil}} - \phi_{\text{fc}}$) | `(ul - fc) / thick` | Computed in `swr_percmicro` from [`bd`](../../../../introduction-1/soils/soils.sol/bd.md), [`awc`](../../../../introduction-1/soils/soils.sol/awc.md), [`clay`](../../../../introduction-1/soils/soils.sol/clay.md), `thick` |
| Daily lateral outflow $Q_{\text{lat}}$ | `latlyr` | Subsurface lateral flow for `ly1 >= 2` in `swr_percmicro` (mm) |
| Lateral adjustment multiplier $c_{\text{lat}}$ | `hru(j)%hyd%latq_co` | [`latq_co`](../../../../introduction-1/hydrology/hydrology.hyd/cn_plntet.md) in `hydrology.hyd` (default `0.3`) |
| Saturated conductivity $K_{\text{sat}}$ | `soil(j)%phys(ly1)%k` | [`soil_k`](../../../../introduction-1/soils/soils.sol/soil_k.md) in `soils.sol` ($\text{mm h}^{-1}$) |
| Hillslope steepness $slp$ & length $L_{\text{hill}}$ | `hru(j)%topo%slope`, `%lat_len` | [`slp`](../../../../introduction-1/hydrology/topography.hyd/slp.md) ($\text{m m}^{-1}$) and [`lat_len`](../../../../introduction-1/hydrology/topography.hyd/lat_len.md) (m; `50.` m fallback if `< 1.e-6`) |

### Changes from SWAT 2009

* SWAT+ introduces the `latq_co` calibration multiplier (`hyd_db%latq_co`) directly in equation 2:3.5.6.
* Lateral flow from the surface layer (`ly1 == 1`) is explicitly set to zero in [`swr_percmicro.f90#L66-L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L66-L67).
* SWAT 2009's intermediate outlet-velocity relations (TR-406 Eqs. 2:3.5.6–2:3.5.8) are folded directly into equation 2:3.5.6 (TR-406 Eq. 2:3.5.9).
* [`topohyd_init.f90#L37-L38`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/topohyd_init.f90#L37-L38) substitutes a `50.` m hillslope length fallback whenever `lat_len < 1.e-6`.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:3.5, Eqs. 2:3.5.1–2:3.5.9, pp. 160–162. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=183)
* Sloan, P. G., and Moore, I. D. (1984). Modeling subsurface stormflow on steeply sloping forested watersheds. *Water Resources Research* 20(12):1815–1822. [DOI](https://doi.org/10.1029/WR020i012p01815)
* Sloan, P. G., Moore, I. D., Coltharp, G. B., and Eigel, J. D. (1983). *Modeling surface and subsurface stormflow on steeply-sloping forested watersheds*. Water Resources Institute Report 142, University of Kentucky, Lexington, KY.
