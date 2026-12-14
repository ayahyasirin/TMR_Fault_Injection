import random
import time
import os

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, ReadOnly, RisingEdge

N_CYCLES = 10_000
MASK = 0xFFFF_FFFF

@cocotb.test()
async def smoke(dut):
    want = f"counter_{os.environ['VARIANT']}"
    assert dut._name == want, f"loaded {dut._name}, expected {want}"

    random.seed(1)
    cocotb.start_soon(Clock(dut.clk, 10,unit="ns").start())

    dut.rst.value = 1
    dut.en.value = 0
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)

    golden=0
    t0 = time.perf_counter()
    for cyc in range(N_CYCLES):
        await FallingEdge(dut.clk) # Drive inputs away from the active edge
        dut.rst.value = 0
        en = random.getrandbits(1) 
        dut.en.value = en

        await RisingEdge(dut.clk)
        await ReadOnly() # Sample after the edge has settled
        if en:
            golden = (golden + 1) & MASK
        got = int(dut.count.value)
        assert got == golden, f"Cycle {cyc}: dut={got} golden={golden}"

    dt = time.perf_counter() - t0
    dut._log.info("%d cycles OK, %.0f cycles/s", N_CYCLES, N_CYCLES/dt)