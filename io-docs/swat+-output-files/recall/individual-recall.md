---
description: Schema, TXT vs CSV layout, period equations, and input mapping for individual recall_*.{txt,csv} output files
---

# Individual Recall Objects

`recall_day`, `recall_mon`, `recall_yr`, and `recall_aa` each have TXT (`4600–4603`) and optional CSV (`4604–4607`) variants opened by [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L182-L243) and written by [`recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L17-L63) for each recall object when `sp_ob%recall > 0` ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L622-L624)). Their intended schema has 24 columns: six identifiers (`hyd_hdr_time`) followed by the 18-value `hyd_output` payload (`hyd_hdr`).

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday.md) | Julian day | n/a |
| [mon](mon.md) | Month | n/a |
| [day](day.md) | Day of month | n/a |
| [yr](yr.md) | Year (omitted in `recall_aa.csv` data rows) | n/a |
| [name](name.md) | Recall-object name (`ob(iob)%name`) | n/a |
| [type](type.md) | Recall-object type (`ob(iob)%typ`) | n/a |
| [flo](flo.md) | Recall water volume | m3 |
| [sed](sed.md) | Sediment | tons |
| [orgn](orgn.md) | Organic nitrogen | kg N |
| [sedp](sedp.md) | Organic / sediment phosphorus | kg P |
| [no3](no3.md) | Nitrate nitrogen | kg N |
| [solp](solp.md) | Soluble phosphorus | kg P |
| [chla](chla.md) | Chlorophyll-a | kg |
| [nh3](nh3.md) | Ammonia nitrogen | kg N |
| [no2](no2.md) | Nitrite nitrogen | kg N |
| [cbod](cbod.md) | Carbonaceous biochemical oxygen demand | kg |
| [dox](dox.md) | Dissolved oxygen | kg |
| [san](san.md) | Sand | tons |
| [sil](sil.md) | Silt | tons |
| [cla](cla.md) | Clay | tons |
| [sag](sag.md) | Small aggregates | tons |
| [lag](lag.md) | Large aggregates | tons |
| [grv](grv.md) | Gravel | tons |
| [null](null.md) | Numeric water-temperature component printed as `null` | deg C |

## TXT vs. CSV layout and unit-collision defects

- **Units row mismatch:** TXT openers write the 24-entry `hyd_hdr_units` (six blank identifier entries, `m^3/s` for `flo`, and `degc` for `null`), whereas CSV openers write the 18-entry `hyd_hdr_units3` (`m^3` for `flo` and blank `"               "` for `null`, with no six blank identifier placeholders) ([`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L187-L238), [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L846-L928)). Consequently, CSV units start under `jday` (`m^3`) and end at column 18 (`san` has a blank entry). Even in TXT, `flo` is printed as a volume (`m^3`) with no division by `86400`, so the table uses `m3`.
- **Missing year in `recall_aa.csv`:** [`recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L58-L61) includes `time%yrc` in `recall_aa.txt` (`4603`) but omits `time%yrc` in `recall_aa.csv` (`4607`), shifting columns 4–23 one column left under the 24-column header:

| Header column (`recall_aa.csv`) | Data position | Value written (`recall_aa.csv`) | Unit |
| --- | ---: | --- | --- |
| `jday`, `mon`, `day` | 1–3 | `time%day`, `time%mo`, `time%day_mo` | n/a |
| `yr` | 4 | `ob(iob)%name` | n/a |
| `name` | 5 | `ob(iob)%typ` | n/a |
| `type` | 6 | `rec_a(irec)%flo` | m3 |
| `flo` … `lag` | 7–21 | `sed` … `sag` | tons / kg N / kg P / kg |
| `grv` | 22 | `rec_a(irec)%lag` | tons |
| `grv` / `null` (shifted) | 23 | `rec_a(irec)%grv` (col 22 under `lag`), `rec_a(irec)%temp` (col 23 under `grv`) | tons / deg C |
| `null` | — | *(no 24th value written)* | — |

{% hint style="warning" %}
**`hru_soil_snap_*` vs. `recall_*` unit collision (confirmed by run at `aa4179fe`):** Because [`output_landscape_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_init.f90#L378-L386) opens `hru_soil_snap_{day,mon,yr,tot}.{txt,csv}` on units `4598–4605` before [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L183-L241) reopens units `4600–4607` for `recall_*` ([`proc_open.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L11-L29)), enabling both `recall` and `hru_cb_snap` causes [`soil_nutcarb_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write.f90#L648-L735) to write 91-column HRU soil snapshot rows into `recall_day.{txt,csv}` (unit `4600`/`4604`, yearly snapshots), `recall_mon.{txt,csv}` (unit `4601`/`4605`, `endsim` snapshots), `recall_yr.txt` (unit `4602`, daily CSV snapshots), and `recall_aa.txt` (unit `4603`, monthly CSV snapshots). Only `recall_yr.csv` (`4606`) and `recall_aa.csv` (`4607`) avoid this collision.
{% endhint %}

## Period accumulation and equations

After `nyskip` warm-up years, daily records accumulate into monthly (`rec_m`) and yearly (`rec_y`, transferred only at `time%end_mo == 1`) `hyd_output` totals; a final partial month is omitted from `_mon`, `_yr`, and `_aa` ([`recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L18-L62)). At `time%end_sim == 1`, average-annual volume and constituent masses divide by `time%yrs_prt` ([`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1478-L1500), [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L146-L189)):

$$X_{\text{aa}} = \frac{1}{Y_{\text{prt}}} \sum_{y} X_{y}, \qquad Y_{\text{prt}} = \frac{D_{\text{prt}}}{365 + N_{\text{leap}} / (N_{\text{yr}} - N_{\text{skip}})}$$

where $X_{\text{aa}}$ is the average-annual water volume (`m3/yr`) or constituent mass (`tons/yr` or `kg/yr`), $X_{y}$ is each full-month-accumulated yearly total, $Y_{\text{prt}}$ is `time%yrs_prt` (`yr`), $D_{\text{prt}}$ is `time%days_prt` (printed simulation days after warm-up), $N_{\text{leap}}$ is `time%num_leap` (leap years in printed years), $N_{\text{yr}}$ is `time%nbyr`, and $N_{\text{skip}}$ is `pco%nyskip`.

The water-temperature component `temp` (printed under `null`) is combined by water-volume weighting in [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1358-L1362) and left unchanged when dividing by $Y_{\text{prt}}$ ([`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1499)):

$$T_{1+2} = \begin{cases} \dfrac{Q_1 T_1 + Q_2 T_2}{Q_1 + Q_2}, & Q_1 + Q_2 > 10^{-6}\text{ m}^3 \\[6pt] 0, & \text{otherwise} \end{cases}$$

where $T_{1+2}$ is the combined temperature (`deg C`), $Q_1$ and $Q_2$ are the two operand water volumes (`m3`), and $T_1$ and $T_2$ are their respective temperatures (`deg C`).

## How Recall inputs become daily output

For types 1–3, [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_read.f90#L163-L172) copies the input `hyd_output` fields directly without converting flow rates or concentrations, and [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L318-L352) copies `ob(icmd)%hd(1)` into `rec_d(irec)`. Check the time basis as well as physical units when preparing [Recall inputs](../../introduction-1/point-sources-and-inlets/recall.rec/README.md) ([`hyd_output` declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L31-L50)).

| Recall input type | Record used by the daily writer |
| --- | --- |
| `1`, daily | Current day-of-year entry (`time%yrc >= start_yr` and `<= end_yr`). A negative daily volume (`flo < 0`) calls [`recall_nut.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_nut.f90#L20-L83). |
| `2`, monthly | Current month entry (`time%yrc >= start_yr` and `<= end_yr`), copied in full on every day of the month. |
| `3`, yearly | Current year entry (`time%yrc >= start_yr .or. time%yrc <= end_yr`), copied in full on every day of the year; `.or.` matches all years when `start_yr <= end_yr`. |

The period writer accumulates those daily copies—for example, a type-2 entry of `100` m3 sums to `3,100` m3 in a 31-day month. Input years after the first stored year advance `iyrs` by one at each year change regardless of skipped years, so year gaps misalign later records ([`recall_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_read.f90#L113-L145)).

Two other `typ` branches are non-functional in `aa4179fe`:
- **Type `0` (subdaily):** [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_read.f90#L45-L47) initializes `istep = 0` and `idaystep = 0` and its [`case (0)` branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_read.f90#L134-L162) executes no payload `read` after `backspace (108)`, writing out of bounds at index `0` without advancing the file.
- **Type `4` (EXCO):** [`main.f90.in`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/main.f90.in#L46-L48) calls `recall_read` before `exco_db_read` when `db_mx%exco_om == 0`, so [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_read.f90#L182-L192) never loads an EXCO record, and [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L348-L350) has `case (4)` commented out—leaving `rec_d(irec)` at zero.

For a negative type-1 volume (`flo < 0`), [`recall_nut.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_nut.f90#L20-L83) subtracts diverted `no3`, `solp`, `nh3`, `no2`, `dox`, and `orgn` from `ch_stor(ichan)` when `ch_stor(ichan)%flo > 10.` m3 without copying those removals into the Recall report; when `ch_stor(ichan)%flo <= 10.` m3, it zeros those six fields on `ob(icmd)%hd(1)` while leaving `sed`, `chla`, `cbod`, `san`–`grv`, and `temp` untouched. Type-2 and type-3 branches do not call `recall_nut`.

[Back to the Recall index](README.md).
