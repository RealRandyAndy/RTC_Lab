"""Zybo FPGA Lab 1 register map and 100 MHz profiler helpers."""

import platform
from contextlib import closing

from regBlock import RegBlock

BRIDGE_BASE = 0x43C00000
CORE_BASE = 0x83C10000

# Word offsets from the FPGA Lab 1 HW/SW interface tables.
INPUT_REGISTER = 0x00  # Buttons [3:0], sliders [7:4].
LED_REGISTER = 0x01
BUZZER_REGISTER = 0x09
PMOD_REGISTER = 0x0F
PROFILER_REGISTER = 0x200  # Bridge register, one tick per 10 ns.


def open_registers(base):
    if not platform.machine().lower().startswith('armv7'):
        raise SystemExit('Run the FPGA exercises on the ARMv7 Zybo with the lab bitstream.')
    try:
        return closing(RegBlock(base, 0x1000))
    except PermissionError:
        raise SystemExit('Cannot access /dev/mem. Use --sudo with the runner if needed.')


def open_bridge():
    return open_registers(BRIDGE_BASE)


def open_core():
    return open_registers(CORE_BASE)


def get_buttons(core):
    return core.get_u32(INPUT_REGISTER) & 0xF


def read_profiler(bridge):
    return bridge.get_u32(PROFILER_REGISTER)


def ticks_to_us(ticks):
    return ticks / 100.0


def print_timing(description, intervals):
    print('{} ({} samples): min {:.2f}, max {:.2f}, mean {:.2f} us'.format(
        description, len(intervals), min(intervals), max(intervals),
        sum(intervals) / len(intervals)
    ))
