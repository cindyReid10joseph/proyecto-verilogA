* Batch demo
.param AV=10
.param VINAMP=0.1
.param FREQ=1000

Vin inp 0 SIN(0 {VINAMP} {FREQ})
E1 out 0 inp 0 {AV}
Rload out 0 10k

.control
set filetype=ascii
tran 10u 5m
wrdata results/case_5.txt time v(inp) v(out)
quit
.endc

.end
