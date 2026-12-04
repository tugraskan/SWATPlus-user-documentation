# Sediment Outflow from Water Bodies

Released water carries suspended sediment at the concentration remaining after settling. Outflow sediment is limited to the mass available in storage.

$$M_{\rm out}=\min(M_{\rm store}, C_{\rm after}V_{\rm out}/10^6)$$

where $M_{\rm out}$ and $M_{\rm store}$ are sediment masses in tonnes, $V_{\rm out}$ is release volume in m$^3$, and $C_{\rm after}$ is the model concentration in g m$^{-3}$.

### Source Code Implementation

[res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L29-L31) computes sediment concentration from mass and stored water. [res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L55-L59) multiplies concentration by release volume, limits outflow mass to the total stored load, and subtracts the outgoing mass.
