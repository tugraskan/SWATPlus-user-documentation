# Salt Outputs

SWAT+ can report salt balances for the basin, routing units, HRUs, channels, aquifers, reservoirs, and wetlands. Configure the salt module and enable the corresponding print periods. Daily, monthly, yearly, and average-annual files use the suffixes `_day`, `_mon`, `_yr`, and `_aa`. Basin salt has TXT files only. See its schema page for how the file opener and writer handle the print settings.

The salt ions always appear in this order: sulfate (`so4`), calcium (`ca`), magnesium (`mg`), sodium (`na`), potassium (`k`), chloride (`cl`), carbonate (`co3`), and bicarbonate (`hco3`). Every name in the Field column below is an exact printed heading.

Daily, monthly, and yearly mass fields generally use kg. Concentrations generally use g/m3. Where available, the average-annual TXT preambles label mass transfers as kg/yr and sometimes use kg/yr for stored mass. See the individual schema pages for how those values are calculated.

The common identifying headings are `jday`, `mon`, `day`, `yr`, `unit`, and `gis_id`. Basin salt output instead begins with `yr`, `mo`, and `jday`.

## How to produce these files

Configure salts (`cs_db%num_salts > 0`) and set the desired daily, monthly, yearly, or average-annual columns to `y` in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md). Use `basin_salt`, `ru_salt`, `hru_salt`, `aqu_salt`, `channel_salt`, and `res_salt` for basin (`basin_salt_*`), routing unit (`rout_unit_salt_*`), HRU (`hru_salt_*`), aquifer (`aquifer_salt_*`), channel (`channel_salt_*`), and reservoir (`reservoir_salt_*`) reports, respectively. Set `csvout` to `y` for CSV copies where the file opener uses that setting. All salt writers run inside the post-warm-up reporting gate (`time%yrs > pco%nyskip`), ignore `pco%day_print`, `pco%int_day`, and `pco%use_obj_labels`, and do not log opened filenames to `files_out.out`. [Print rows](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L601-L656), [Reporting gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441), [File creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_salt.f90#L16-L18)

For `wetland_salt_*`, enable the same periods on both `wetland_salt` and `res_salt`. This source revision uses `wetland_salt` to open the files and `res_salt` to write the data rows. The file opener also requires a reservoir object (`sp_ob%res > 0`), and wetland data rows require a full HRU with a wetland assignment. If `res_salt` is enabled when `sp_ob%res == 0` or `wetland_salt` is disabled, the wetland writer writes to unopened Fortran units (`fort.5090`–`fort.5097`). [Wetland file creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_salt.f90#L852-L855), [Wetland data writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wet_salt_output.f90#L41), [Wetland caller](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L473-L477)

Note on CSV copies: where CSV output is opened (`rout_unit_salt_*`, `channel_salt_*`, `aquifer_salt_*`, `reservoir_salt_*`, `wetland_salt_*`), CSV files omit the multi-line TXT title and legend preamble; see each schema page for exact TXT vs CSV differences and `_aa` averaging behavior. HRU-level salt files (`hru_salt_*`) are documented on the [HRU salt](../hru-salt/README.md) page.

## File schemas

| File family | Schema |
| --- | --- |
| `basin_salt_*` | [Basin salt balance](basin-salt-balance.md) |
| `rout_unit_salt_*` | [Routing-unit salt balance](routing-unit-salt-balance.md) |
| `channel_salt_*` | [Channel salt](channel-salt.md) |
| `aquifer_salt_*` | [Aquifer salt](aquifer-salt.md) |
| `reservoir_salt_*`, `wetland_salt_*` | [Reservoir and wetland salt](reservoir-wetland-salt.md) |
