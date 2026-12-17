# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 140
$comment Determine runtime jitter of for-loop with profiler register
"""

import time

from zybo_hw import PMOD_REGISTER, open_bridge, open_core, print_timing, read_profiler, ticks_to_us

#  TODO: 1) Determine the runtime jitter of the for-loop
#
#
sleep_s = 0.001
intervals = []
with open_bridge() as bridge, open_core() as core:
    previous = core.get_u32(PMOD_REGISTER)
    output_config = previous & ~0x1FF  # Select software output, clear the eight data bits.
    try:
        read_profiler(bridge)
        for counter in range(1000):
            core.set_u32(PMOD_REGISTER, output_config | (counter & 0xFF))
            time.sleep(sleep_s)
            intervals.append(ticks_to_us(read_profiler(bridge)))
    finally:
        core.set_u32(PMOD_REGISTER, previous)

print_timing('PMOD loop interval', intervals)
print('Peak-to-peak jitter: {:.2f} us'.format(max(intervals) - min(intervals)))
print('Error relative to 1 ms sleep: {:.2f} to {:.2f} us'.format(
    min(intervals) - 1000, max(intervals) - 1000
))
