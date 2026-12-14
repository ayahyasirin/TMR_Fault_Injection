SIM = verilator
VARIANT ?= v0
export VARIANT
TOPLEVEL_LANG = verilog
VERILOG_SOURCES = $(PWD)/../rtl/counter_$(VARIANT).v
COCOTB_TOPLEVEL = counter_$(VARIANT)
COCOTB_TEST_MODULES ?= test_smoke
WAVES ?= 1
SIM_BUILD = sim_build_$(SIM)_$(VARIANT)

include $(shell cocotb-config --makefiles)/Makefile.sim