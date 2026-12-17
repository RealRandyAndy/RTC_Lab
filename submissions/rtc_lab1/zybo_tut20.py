# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 150
$comment Determine min/max/average times to access pmod pins
"""

import time

from zybo_hw import PMOD_REGISTER, open_bridge, open_core, print_timing, read_profiler, ticks_to_us

#  TODO: 1) for 1000 write operations to the pmod, determine min, max and average times
#        2) print the results
#
intervals = []
with open_bridge() as bridge, open_core() as core:
    previous = core.get_u32(PMOD_REGISTER)
    output_config = previous & ~0x1FF
    try:
        for counter in range(1000):
            value = output_config | (counter & 0xFF)
            read_profiler(bridge)  # Start immediately before the write.
            core.set_u32(PMOD_REGISTER, value)
            ticks = read_profiler(bridge)
            intervals.append(ticks_to_us(ticks))
            time.sleep(0.001)  # Keep the delay outside the timed interval.
    finally:
        core.set_u32(PMOD_REGISTER, previous)

print_timing('PMOD write interval, including profiler access overhead', intervals)
