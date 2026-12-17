# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 130
$comment RegBlock example with dma bridge - reading profiler time stamps
"""

import time

from zybo_hw import open_bridge, print_timing, read_profiler, ticks_to_us

#  TODO:  determine the min, max and average delta times of the for-loop iterations in usec
with open_bridge() as bridge:
    read_profiler(bridge)  # Prime the profiler. Each read starts the next interval.
    intervals = []
    for _ in range(10):
        time.sleep(0.1)
        intervals.append(ticks_to_us(read_profiler(bridge)))

print('Intervals (us):', intervals)
print_timing('Loop interval', intervals)
print('Requested sleep: 100000 us. The profiler also sees loop and scheduling overhead.')
