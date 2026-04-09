.param AV=10
.param VINAMP=0.3
.param FREQ=1k

Vin inp 0 SIN(0 {VINAMP} {FREQ})
Vref inn 0 0

A1 out 0 inp inn amp_sat Av={AV} Vmax=5 Vmin=-5
Rload out 0 10k

.control
pre_osdi amp_sat.osdi
set filetype=ascii
tran 10u 5m
wrdata results/base.txt time v(inp) v(out)
quit
.endc

.end