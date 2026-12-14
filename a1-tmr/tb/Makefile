#usage make (Icarus)
#usage make SIM=verilator
SIM = verilator
TOPLEVEL_LANG = verilog
VERILOG_SOURCES = $(PWD)/../rtl/counter_v0.v
COCOTB_TOPLEVEL = counter_v0
COCOTB_TEST_MODULES = test_inject_a
WAVES = 1

include $(shell cocotb-config --makefiles)/Makefile.sim