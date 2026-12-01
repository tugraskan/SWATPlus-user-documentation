---
description: "Incoming heading over a configured constituent scalar"
---

# sor_in

The dormant incoming header places `sor_in` at position 14 (`csin_hyd_hdr%sor`), followed by two `cs_*_solsor` headings (`sol_out`, `sor_out`) per configured constituent. At position 14 the data write list supplies configured constituent 2 when the configured count is at least two (mass in `kg` for pesticides and salts; `0` for pathogens and heavy metals). [Header fields](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L579-L620) · [Scalar write list](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsin_output.f90#L22-L62)

The incoming writer call is commented out in this revision. See [incoming streams](README.md#incoming-streams) for widths and the yearly metals CSV header exception. [Disabled reporting call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L627)
