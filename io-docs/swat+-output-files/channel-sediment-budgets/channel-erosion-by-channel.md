# Channel Erosion by Channel

`ch_sedbud_*` writes one row per SWAT-DEG channel at the requested interval. The `_d`, `_m`, `_y`, and `_a` suffixes select daily, monthly, yearly, and average-annual files in TXT and optional CSV. [File creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_sd_channel.f90#L348-L412), [Writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_sedbud_output.f90#L13-L102).

{% hint style="warning" %}
On SWAT+ dev each row has **17 values but the heading and unit definitions have 16 fields**. The writer prints `ob_days` after `fp_km2`, and the header has no name or unit entry for it ([headings and units](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L532-L570)). From position 11 on, each heading sits one column to the left of its value (in `.csv`, the unit line also shifts one column left from position 11 and leaves `fp_mm` without a unit entry; in `.txt`, list-directed writing collapses the seven leading blank identifier unit strings to 9 tokens under 16 headings and 17 data values). Read the columns by the order in the table below.
{% endhint %}

| Position | Field | Description | Unit |
| ---: | --- | --- | --- |
| 1 | `jday` | Day of year | n/a |
| 2 | `mon` | Month | n/a |
| 3 | `day` | Day of month | n/a |
| 4 | `yr` | Calendar year | n/a |
| 5 | `ichan` | Index within the SWAT-DEG channel list | n/a |
| 6 | `ob` | Channel object's GIS ID | n/a |
| 7 | `name` | Channel object name | n/a |
| 8 | `wid` | Channel width when the row is written | m |
| 9 | `dep` | Channel depth when the row is written | m |
| 10 | `fp_km2` | Floodplain area estimate (`5 × width × length`) when the row is written | km² |
| 11 | `ob_days` (no heading) | Days with overbank flow | days |
| 12 | `ebank_t` | Bank erosion mass | tons |
| 13 | `ebtm_t` | Bed erosion mass | tons |
| 14 | `ebank_m` | Bank cutting distance | m |
| 15 | `ebtm_m` | Bed cutting depth | m |
| 16 | `fp_t` | Floodplain sediment deposited | tons |
| 17 | `fp_mm` | Floodplain deposition thickness | mm |

Positions 8–10 are the channel's current geometry (`sd_ch(ichan)%chw`, `%chd`, `%fp_km2`), not accumulated values; in monthly, yearly, and average-annual rows they are the values on the day the row is written ([`ch_sedbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_sedbud_output.f90#L20-L98)). The floodplain area is recomputed each day the channel has inflow ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L300-L304)).

The simulation clears the per-channel records at the start of each day ([daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L241-L245)). A channel adds to them only when its inflow exceeds `1.e-6` m³ ([inflow gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L81-L82)); the near-zero-length channel bypass (`chl <= 1.e-3` km) skips the calculation ([channel bypass](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L377-L408)). Reporting starts after `nyskip`, and the daily report checks only `pco%sd_chan%d == "y"` (ignoring `day_print` and `int_day`) ([report calls](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441-L450), [daily gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_sedbud_output.f90#L20-L30)).

`ob_days` counts days on which the overbank fraction of flow exceeds `0.05` ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L137-L140)). `fp_mm` spreads the deposited mass over the floodplain area, assuming a bulk density of 1 t/m³ ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L300-L304)).

## Erosion and deposition calculations

- **Values used by the daily routine.** On SWAT+ dev, `sd_channel_sediment3` no longer overwrites `bankfull_flo`, `fp_inun_days`, `d50`, and `bed_exp` with fixed values; the channel inputs are used ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L75-L79)).
- **Floodplain deposition (dev).** The fraction of flow that goes overbank is clamped to `[0, 1]`, and when `fr_ob > 0.05` the routine overwrites the log-based `fp_inun_days` trapping equation with an exponential residence expression ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L108-L162)):

$$
f_{\text{ob}} = \min\!\left(1, \max\!\left(0, \; 0.8 \frac{Q_p^3}{Q_p^3 + Q_{\text{bf}}^3}\right)\right), \qquad
E_{\text{trap}} = 1 - \exp\!\left(-\frac{A_{\text{fp}}}{V_{\text{ob}}}\right), \qquad
M_{\text{fp,dep}} = E_{\text{trap}} \, f_{\text{ob}} \, S_{\text{in}}
$$

where $f_{\text{ob}}$ is the overbank flow fraction, $Q_p$ (`m3/s`) is peak flow rate, $Q_{\text{bf}}$ (`m3/s`) is `bankfull_flo` times the bankfull rating-curve flow (`elev(2)%flo_rate`), $E_{\text{trap}}$ is floodplain trapping efficiency, $A_{\text{fp}} = 5 \times \text{chw} \times \text{chl} \times 1000$ (`m2`) is floodplain area, $V_{\text{ob}} = f_{\text{ob}} \, V_{\text{in}}$ (`m3`) is overbank volume, $S_{\text{in}}$ (`tons`) is inflow sediment mass, and $M_{\text{fp,dep}}$ (`tons`) is floodplain sediment deposition (`fp_dep`; organic N and P deposition multiply by `n_dep_enr` and `p_dep_enr`).

- **Bank erosion (dev).** The daily routine fixes the cover factor at `1.0` and `w_yr` at `0.02` (so `cov_fact` and `erod_fact` have no effect) and computes daily bank cutting and eroded mass ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L209-L271)):

$$
E_{\text{max}} = \frac{0.02 \cdot W}{3.65}, \qquad
v_{\text{cr}} = 0.8 \cdot 0.87 \, e^{0.0202 \, C_{\text{clay}}}, \qquad
E_{\text{bank,m}} = E_{\text{max}} \cdot \frac{1}{1 + e^{-2(v_{\text{rch}}/v_{\text{cr}} - 1)}} \cdot \frac{1}{1 + e^{-20(Q_p / (0.6 Q_{\text{bf,rc}}) - 1)}}
$$

where $E_{\text{max}}$ (`m/day`) is maximum daily bank cut, $W$ (`m`) is channel width `chw`, $v_{\text{cr}}$ (`m/s`) is critical velocity, $C_{\text{clay}}$ (`%`) is bank clay percentage `ch_clay`, $v_{\text{rch}} = 0.33 \, v_{\text{bend}} + 0.66 \, v$ mixes the dimensionless sinuosity factor with channel velocity $v$ (`m/s`), and $Q_{\text{bf,rc}}$ (`m3/s`) is `ch_rcurv(ich)%elev(2)%flo_rate`. Eroded bank mass is `ebank_t = ebank_m * chd * ch_bd * chl * 1000.`, and in-channel deposition is `wash_bed_fr * ebank_t`.

- **Bed erosion.** Bed cutting requires slope above `1.e-6` and velocity above $v_{\text{cr,bed}} = 0.293 \sqrt{d_{50}}$ ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L273-L298)):

$$
E_{\text{btm,m}} = 0.0001 \left(\frac{v}{0.293 \sqrt{d_{50}}}\right)^{b_{\text{exp}}}, \qquad
E_{\text{btm,t}} = 1000 \cdot E_{\text{btm,m}} \cdot W \cdot L \cdot \rho_b
$$

where $E_{\text{btm,m}}$ (`m`) is daily bed cutting depth, $d_{50}$ (`mm`) is median bed sediment size, $b_{\text{exp}}$ is `bed_exp`, $L$ (`km`) is channel length `chl`, $\rho_b$ (`t/m3`) is bulk density `ch_bd`, and $E_{\text{btm,t}}$ (`tons`) is gross bed erosion mass written to `ebtm_t` here and in `chanbud_order_*`. The [nutrient and sediment budget](channel-nutrient-sediment-budget.md) instead writes `bed_ero = wash_bed_fr * ebtm_t`, and the line that would add `bed_ero` to the routed hydrograph is commented out ([budget assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L414-L421)).

Monthly and yearly rows sum positions 11–17 over the period (including `ob_days`); average-annual rows divide those sums by `time%yrs_prt` ([period accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_sedbud_output.f90#L17-L100), [addition and division](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L696-L721)).

If the run ends before the last day of the month, the yearly accumulator adds the remaining monthly values (`ch_morphm`) at `time%end_yr == 1`, so that partial month is included in `_y` and `_a` even though no separate monthly row is written. The [stream-order writer](channel-erosion-by-order.md) follows the same rule. [Month and year writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_sedbud_output.f90#L36-L81).

[Back to the Channel Sediment Budgets index](README.md).
