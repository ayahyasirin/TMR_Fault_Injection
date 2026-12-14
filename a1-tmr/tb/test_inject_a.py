import random
import time

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, ReadOnly, RisingEdge, Timer

N_CYCLES = 10_000
MASK = 0xFFFF_FFFF
INJ_CYCLE = 500
INJ_BIT = 7

@cocotb.test()
async def inject_bit_flip(dut):
    random.seed(1)
    cocotb.start_soon(Clock(dut.clk, 10,unit="ns").start())

    dut.rst.value = 1
    dut.en.value = 0
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)

    golden=0
    offset = 0

    #t0 = time.perf_counter()

    for cyc in range(N_CYCLES):
        await FallingEdge(dut.clk) # Drive inputs away from the active edge

        if cyc==INJ_CYCLE:
            before = int(dut.q.value)
            dut.q.value = before ^ (1<<INJ_BIT)

            await Timer(1,unit="ns")
            after = int(dut.q.value)
            assert before^after == 1 << INJ_BIT, "more or fewer than one bit changed"
            
            offset = (after - before) & MASK
            dut._log.info("Cycle: %d bit %d flipped 0x%08x -> 0x%08x", cyc, INJ_BIT, before, after)

        dut.rst.value = 0
        en = random.getrandbits(1) 
        dut.en.value = en

        await RisingEdge(dut.clk)
        await ReadOnly() # Sample after the edge has settled
        if en:
            golden = (golden + 1) & MASK
        expected = (golden + offset) & MASK
        got = int(dut.count.value)
        assert got == expected, f"Cycle {cyc}: dut={got} expected={expected}"

    dut._log.info("deviation stayed at %+d for %d cycles", offset if offset < 2**31 else offset - 2**32, N_CYCLES-INJ_CYCLE)