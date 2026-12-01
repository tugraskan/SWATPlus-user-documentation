# Hydrographs

Set the desired period columns on the `hyd` row of [`print.prt`](../../introduction-1/simulation-settings/print.prt/README.md) to `y` (read positionally when `use_obj_labels = n` or by row label `"hyd"` when `use_obj_labels = y`; [`basin_print_codes_read.f90#L131`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L131), [`basin_print_codes_read.f90#L577-L584`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L577-L584)). Set `csvout = y` for matching CSV files. Daily rows follow the daily print window (`day_start`/`yrc_start`–`day_end`/`yrc_end`) and `int_day` interval, and both `hydin_*` and `hydout_*` writers run only after the `nyskip` warm-up years. [File openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L19-L139), [outgoing writer call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L421-L430), [`nyskip` gate and incoming call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441).

* hydin\_day.txt
* hydout\_day.txt
* hydin\_mon.txt
* hydout\_mon.txt
* hydin\_yr.txt
* hydout\_yr.txt
* hydin\_aa.txt
* hydout\_aa.txt

The same `hyd` period switches also open `deposition_{day,mon,yr,aa}` TXT files and optional CSV companions ([`header_hyd.f90#L143-L204`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L143-L204)). Those 24-column object-level records are documented separately on [Hydrograph Deposition](deposition.md), and unlike `hydin_*` and `hydout_*`, `hyddep_output` is **not** gated by `nyskip`. `header_hyd` also opens `hydcon.out` / `hydcon.csv` when `hydcon = y` ([`header_hyd.f90#L9-L16`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L9-L16)), documented in [Debugging Outputs](../debugging-outputs.md).

Each row represents a connection and its selected hydrograph type. A pair of objects can have more than one connection. In the incoming files, the row starts with the receiving object. In the outgoing files, it starts with the source object. [Incoming loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydin_output.f90#L15-L29), [outgoing loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L421-L430), [`hydin_output` call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L626).

## What the connection rows measure

- **Outgoing.** The routing command takes the selected hydrograph from the processed source object and applies the outgoing connection fraction before writing or accumulating the row. The reported volume and masses already include that fraction. Because `exco` objects are excluded from the `cmd_next` command chain ([`hyd_connect.f90#L515`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyd_connect.f90#L515)) and `gwflow` advances `icmd` across all `sp_ob%gwflow` cells before outgoing reporting ([`command.f90#L293-L298`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L293-L298)), `exco` objects and intermediate `gwflow` cells do not emit `hydout_*` rows (receivers of `exco` still appear in `hydin_*`). [Outgoing snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L421-L430).
- **Incoming.** For receivers other than full HRUs, HRU-LTEs, and routing units, the command applies the incoming connection fraction to the selected source hydrograph and saves it in the per-connection output record. Full HRUs, HRU-LTEs, and routing units use the separate runon and subsurface routing branch. That branch leaves the incoming report payload at zero even when water is routed to those objects. The writer still loops over their incoming connections. [Receiver branches](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L110-L215), [daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydin_output.f90#L15-L33).
- **Routing-unit and `modflow` expansion.** When setup expands a connection to a routing unit into connections to its members, each added incoming connection uses the outgoing fraction times the member's fraction and stores the source property index (`ob(i)%props`) in `typ_no`, while a direct entry stores the source object number (`ob(i)%num`); the legacy `modflow` all-channel expansion leaves `typ_no` at `0`. [Connection setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyd_connect.f90#L360-L401).

{% tabs %}
{% tab title="In" %}
| Field    | Description                                     | Unit |
| -------- | ----------------------------------------------- | ---- |
| [jday](jday-in.md) | Julian Day | n/a |
| [mon](mon-in.md) | Month | n/a |
| [day](day-in.md) | Day of the month | n/a |
| [yr](yr-in.md) | Year | n/a |
| [name](name-in.md) | Name of the receiving object | n/a |
| [type](type-in.md) | Type of the receiving object | n/a |
| [objtyp](objtyp-in.md) | Type of the source object | n/a |
| [typ_no](typ_no-in.md) | ID of the source object | n/a |
| [hyd_typ](hyd_typ-in.md) | Type of the incoming hydrograph | n/a |
| [fraction](fraction-in.md) | Fraction of the incoming hydrograph | fraction |
| [flo](flo-in.md) | Incoming water volume | m3 |
| [sed](sed-in.md) | Incoming sediment | tons |
| [orgn](orgn-in.md) | Incoming organic nitrogen | kg N |
| [sedp](sedp-in.md) | Incoming sediment phosphorus | kg P |
| [no3](no3-in.md) | Incoming nitrate nitrogen | kg N |
| [solp](solp-in.md) | Incoming soluble phosphorus | kg P |
| [chla](chla-in.md) | Incoming Chlorophyll-a | kg |
| [nh3](nh3-in.md) | Incoming ammonia nitrogen | kg N |
| [no2](no2-in.md) | Incoming nitrite nitrogen | kg N |
| [cbod](cbod-in.md) | Incoming carbonaceous biochemical oxygen demand | kg |
| [dox](dox-in.md) | Incoming dissolved oxygen | kg |
| [san](san-in.md) | Incoming sand | tons |
| [sil](sil-in.md) | Incoming silt | tons |
| [cla](cla-in.md) | Incoming clay | tons |
| [sag](sag-in.md) | Incoming small aggregates | tons |
| [lag](lag-in.md) | Incoming large aggregates | tons |
| [grv](grv-in.md) | Incoming gravel | tons |
| [null](null-in.md) | Numeric water-temperature component printed as null | deg C |
{% endtab %}

{% tab title="Out" %}
| Field    | Description                                     | Unit |
| -------- | ----------------------------------------------- | ---- |
| [jday](jday-out.md) | Julian Day | n/a |
| [mon](mon-out.md) | Month | n/a |
| [day](day-out.md) | Day of the month | n/a |
| [yr](yr-out.md) | Year | n/a |
| [name](name-out.md) | Name of the source object | n/a |
| [type](type-out.md) | Type of the source object | n/a |
| [objtyp](objtyp-out.md) | Type of the receiving object | n/a |
| [typ_no](typ_no-out.md) | ID of the receiving object | n/a |
| [hyd_typ](hyd_typ-out.md) | Type of the outgoing hydrograph | n/a |
| [fraction](fraction-out.md) | Fraction of the outgoing hydrograph | fraction |
| [flo](flo-out.md) | Outgoing water volume | m3 |
| [sed](sed-out.md) | Outgoing sediment | tons |
| [orgn](orgn-out.md) | Outgoing organic nitrogen | kg N |
| [sedp](sedp-out.md) | Outgoing sediment phosphorus | kg P |
| [no3](no3-out.md) | Outgoing nitrate nitrogen | kg N |
| [solp](solp-out.md) | Outgoing soluble phosphorus | kg P |
| [chla](chla-out.md) | Outgoing Chlorophyll-a | kg |
| [nh3](nh3-out.md) | Outgoing ammonia nitrogen | kg N |
| [no2](no2-out.md) | Outgoing nitrite nitrogen | kg N |
| [cbod](cbod-out.md) | Outgoing carbonaceous biochemical oxygen demand | kg |
| [dox](dox-out.md) | Outgoing dissolved oxygen | kg |
| [san](san-out.md) | Outgoing sand | tons |
| [sil](sil-out.md) | Outgoing silt | tons |
| [cla](cla-out.md) | Outgoing clay | tons |
| [sag](sag-out.md) | Outgoing small aggregates | tons |
| [lag](lag-out.md) | Outgoing large aggregates | tons |
| [grv](grv-out.md) | Outgoing gravel | tons |
| [null](null-out.md) | Numeric water-temperature component printed as null | deg C |
{% endtab %}
{% endtabs %}


At source revision `aa4179fe`, the [incoming](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydin_output.f90#L20) and [outgoing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydout_output.f90#L22) writers print the 28 fields in each table in order. The final `null` is a numeric temperature component in degrees C. The printed flow units say `m^3/s`, but `hyd_output%flo` is [declared as water volume](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L32), and these writers do not convert it to a rate; the table uses `m3` for the actual volume convention. Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1337-L1500) combine temperature by water-volume weighting, and division by years leaves temperature unchanged.

In the TXT variants (`hydin_*.txt`, `hydout_*.txt`), `header_hyd` writes `hyd_hdr_units2` with list-directed output ([`header_hyd.f90#L23`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L23), [`header_hyd.f90#L85`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L85)), which collapses the 10 leading blank identifier fields ([`hydrograph_module.f90#L931-L940`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L931-L940)) and emits only **18** whitespace-delimited unit tokens (`m^3/s` through `degc`) under **28** column headings. The CSV headers use explicit `'(*(G0.6,:","))'` formatting ([`header_hyd.f90#L28-L29`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_hyd.f90#L28-L29)) and retain all 10 empty comma-delimited fields before `m^3/s` (28 fields).

Both writers transfer monthly values to the yearly accumulator only at calendar month end. If the simulation ends before the last day of a month, the final partial month can appear in daily records while its values remain outside the yearly and average-annual totals (while `time%yrs_prt` includes those days). [Month and year flags](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L177-L190), [incoming accumulator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydin_output.f90#L32-L62), [outgoing accumulator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydout_output.f90#L37-L71).

{% hint style="warning" %}
The yearly incoming CSV file `hydin_yr.csv` inserts an extra receiving-object number (`ob(icmd)%num`) between `type` and `objtyp`: 29 data values under 28 printed headings. The yearly TXT file `hydin_yr.txt` and all other `hydin_*`/`hydout_*` periods do not include that extra value. Confirmed in source ([`hydin_output.f90#L55-L58`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydin_output.f90#L55-L58)) and `aa4179fe` `Osu_1hru` simulation output.
{% endhint %}
