# Reservoirs

Reservoirs are standalone impoundment objects situated directly on the main channel network. Each reservoir intercepts upstream inflows, precipitation, and groundwater exchanges, modifying downstream flow regimes through storage-area detention, evaporation, seepage, water-allocation withdrawals, and regulated or uncontrolled releases.

![Figure 8:1.1: Components of a reservoir with flood water detention features (After Ward and Elliot, 1995).](../../../../.gitbook/assets/Picture1.png)

The daily reservoir water balance is:

$$V = V_{\text{stored}} + V_{\text{flowin}} + V_{\text{pcp}} - V_{\text{evap}} - V_{\text{seep}} - V_{\text{flowout}}$$

where $V$ is end-of-day storage ($\text{m}^3$), $V_{\text{stored}}$ is beginning-of-day storage ($\text{m}^3$), $V_{\text{flowin}}$ is inflow volume ($\text{m}^3$), $V_{\text{pcp}}$ is direct rainfall ($\text{m}^3$), $V_{\text{evap}}$ is evaporation ($\text{m}^3$), $V_{\text{seep}}$ is bed seepage ($\text{m}^3$), and $V_{\text{flowout}}$ is reservoir release ($\text{m}^3$).

Topics covered in this section:
- [Surface Area](surface-area.md) — principal/emergency volume-area power curve and runtime defaults.
- [Precipitation](precipitation.md) — direct rainfall additions onto reservoir surface area.
- [Evaporation](evaporation.md) — open-water evaporation loss and storage capping.
- [Seepage](seepage.md) — bed hydraulic conductivity seepage and 2D groundwater linkage.
- [Outflow](outflow/README.md) — uncontrolled spillways, measured discharge, target releases, and lag smoothing.

### Source Code Implementation

Reservoirs are initialized in [`res_initial.f90#L30-L178`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L30-L178) and simulated daily in [`res_control.f90#L43-L261`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L261). Prior to the operational start date (`iyres`, `mores`), [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44) bypasses impoundment storage and passes incoming water directly downstream ([`res_control.f90#L261`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L261)). Once operational, `res_control` executes in order: (1) climate lapse adjustment if `bsn_cc%lapse == 1`, (2) adding `ht1` inflow, (3) POD water allocation withdrawals (`wallo_control`), (4) updating 60-month inflow/demand history, (5) computing release via decision tables (`rel_tbl == "d"` -> `conditions` -> `res_hydro` -> exponential lag smoothing -> `res_sediment`) or condition tables (`else` -> `res_rel_conds`, which skips `res_sediment` — logged in `MODEL_ISSUES.md`), (6) sequentially adding `precip` and capping `ht2%flo`, `evap`, and `seep` at remaining storage, and (7) updating surface area `area_ha`.

| Input | How SWAT+ uses it |
| --- | --- |
| [`reservoir.res`](../../../../introduction-1/reservoirs/reservoir.res/README.md) | Assigns `init`, `hyd`, `rel`, `sed`, and `nut` pointers for each reservoir |
| [`hydrology.res`](../../../../introduction-1/reservoirs/hydrology.res/README.md) | Defines operational start date, principal/emergency volume & area, `k`, `evap_co`, and outflow smoothing lags |
| [`res_rel.dtl`](../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Decision tables governing reservoir outflow when `rel_tbl == "d"` |
| [`res_conds.dat`](../../../../introduction-1/reservoirs/res_conds.dat/README.md) | Alternative condition-table release rules when `rel_tbl /= "d"` |
