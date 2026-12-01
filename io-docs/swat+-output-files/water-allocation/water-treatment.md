# Water-Treatment Diagnostics

The `wallo_treat_day`, `wallo_treat_mon`, `wallo_treat_yr`, and `wallo_treat_aa` TXT and CSV files report water-treatment diagnostics. See the [Water Allocation index](README.md#how-to-produce-these-files) for the shared `water_allo` print setting.

{% hint style="warning" %}
All variants print 24 headings. Daily TXT writes 24 values, but all CSV and monthly/yearly/AA TXT write only 23 because `jday` is omitted. Treatment writes identifier before name, opposite to the common header. On the units row (`wallo_use_hdr_units`), CSV preserves 24 comma-separated fields (`6` blank prefix slots, `17` units, `1` blank tail), whereas list-directed TXT collapses the blanks into `17` space-separated unit tokens ([units header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/water_allocation_module.f90#L310-L336)). Read the actual prefix and 18-value tail, not the printed headings alone.
{% endhint %}

| Report variant | Actual prefix before the 18-component hydrograph | Total values |
| --- | --- | ---: |
| Daily treatment TXT | jday, mon, day, yr, itrt, name | 24 |
| Monthly/yearly/AA treatment TXT | mon, day, yr, itrt, name | 23 |
| All treatment CSV | mon, day, yr, itrt, name | 23 |

The table preserves the common printed heading order. In treatment rows, identifier and name are reversed relative to that header. In 23-value rows, omitted `jday` shifts the remaining values another position: the numeric tail begins at position 6, the printed `flo` position contains sediment, and the final numeric temperature is at position 23 under `grv`, with no value corresponding to the terminal heading `null`.

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-water-use-and-treatment.md) | Day of year; omitted in 23-value rows | n/a |
| [mon](mon-water-use-and-treatment.md) | Reporting month | n/a |
| [day](day-water-use-and-treatment.md) | Reporting day of month | n/a |
| [yr](yr-water-use-and-treatment.md) | Reporting calendar year | n/a |
| [name](name.md) | Treatment name; written after the index | n/a |
| [use](use.md) | Treatment-object index; written before the name | n/a |
| [flo](flo.md) | Water-volume change/removal | m3 |
| [sed](sed.md) | Sediment-mass change/removal | tons |
| [orgn](orgn.md) | Organic-nitrogen change/removal | kg N |
| [sedp](sedp.md) | Organic-phosphorus change/removal | kg P |
| [no3](no3.md) | Nitrate-nitrogen change/removal | kg N |
| [solp](solp.md) | Soluble-phosphorus change/removal | kg P |
| [chla](chla.md) | Chlorophyll-a change/removal | kg |
| [nh3](nh3.md) | Ammonia-nitrogen change/removal | kg N |
| [no2](no2.md) | Nitrite-nitrogen change/removal | kg N |
| [cbod](cbod.md) | Carbonaceous oxygen-demand change/removal | kg |
| [dox](dox.md) | Dissolved-oxygen change/removal | kg |
| [san](san.md) | Sand-mass change/removal | tons |
| [sil](sil.md) | Silt-mass change/removal | tons |
| [cla](cla.md) | Clay-mass change/removal | tons |
| [sag](sag.md) | Small-aggregate mass change/removal | tons |
| [lag](lag.md) | Large-aggregate mass change/removal | tons |
| [grv](grv.md) | Gravel-mass change/removal | tons |
| [null](null.md) | Numeric temperature component | deg C |

## Diagnostic meaning and periods

The treatment loop reuses the same working hydrograph across PORs. Each pass scales its flow, converts its concentrations to masses, and caps flow and masses against the allocated stored water. A later POR starts from the preceding pass's result, so the order of PORs can change the reported removal values. [Treatment loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_treatment.f90#L60-L85), [Allocation return rows](allocation-transactions.md#what-the-por-rows-report)

The [treatment producer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_treatment.f90#L79) resets `wal_tr_omd(iwtp)` on entry, then adds allocated stored inflow minus treated outflow across PORs. This reports change/removal, not the complete routed effluent. Repeated calls for one treatment object do not guarantee a sum across all calls because the producer resets the record per call. Note also that the writer loops `itrt = 1, wtps` (`wtps_wuses.wal`) but prints [`om_treat_name(itrt)`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/om_treat_read.f90#L39-L43) from `om_treat.wal` rather than `wtp(itrt)%name`, which mismatches names or reads out of bounds if `wtps` exceeds `om_treat.wal` records.

The writer runs only after `nyskip` (`time%yrs > pco%nyskip`); `day_start`/`day_end` and `int_day` do not gate it. It adds daily records to monthly arrays, monthly to yearly at month end (`time%end_mo == 1`), yearly to average annual at year end (`time%end_yr == 1`), and clears the daily/monthly/yearly records independently of their respective print flags. Average annual (`time%end_sim == 1`) divides by fractional printed years `time%yrs_prt` (which annualizes partial-year simulations). These operations sum volumes/masses; they do not make flow rates. The printed `flo` unit `m^3/s` conflicts with the m3 component and the absence of a rate conversion.

A final partial month stays in the monthly accumulator. The writer emits no monthly row for it and omits those days from the yearly and average-annual sums, even if daily files contain their values. [Period accumulation and writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_treat_output.f90#L13-L76)

The literal `null` labels numeric `hyd_output%temp`, not a blank placeholder. Addition uses volume weighting when combined flow exceeds 1e-6 and zero otherwise; division leaves temperature unchanged. Thus temperature is not a summed mass or a validated temperature of removed material. See [the hydrograph operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1337).

## CSV file routing limitations

The [yearly treatment CSV opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_water_allocation.f90#L296-L300) opens `wallo_treat_yr.csv` on unit **3126**, while its headers and [data writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_treat_output.f90#L55) target unopened unit **3136**. In `Osu_1hru` runtime runs (`aa4179fe`, `0` treatment objects), `wallo_treat_yr.csv` was confirmed empty (`0` bytes) while `wallo_treat_day.csv`, `wallo_treat_mon.csv`, and `wallo_treat_aa.csv` received 3-line headers; by source reading, yearly treatment CSV records write to default unit `fort.3136` instead of `wallo_treat_yr.csv`.

[Back to the Water Allocation index](README.md).
