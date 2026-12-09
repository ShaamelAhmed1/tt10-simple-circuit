
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Start simple circuit test")

    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    test_cases = [
        (0, 0, 0, 1, 1),
        (0, 0, 1, 0, 0),
        (0, 1, 0, 1, 1),
        (0, 1, 1, 0, 0),
        (1, 0, 0, 1, 1),
        (1, 0, 1, 0, 0),
        (1, 1, 0, 1, 1),
        (1, 1, 1, 1, 0)
    ]

    for A, B, C, x, y in test_cases:

        dut.ui_in.value = A | (B << 1) | (C << 2)

        await ClockCycles(dut.clk, 25)
        await Timer(1, units="ns")

        expected = x | (y << 1)

        assert int(dut.uo_out.value) == expected
        assert int(dut.uio_out.value) == 0
        assert int(dut.uio_oe.value) == 0

        dut._log.info(
            f"PASS: A={A}, B={B}, C={C}, x={x}, y={y}"
        )

    dut._log.info("All 8 test cases passed")
