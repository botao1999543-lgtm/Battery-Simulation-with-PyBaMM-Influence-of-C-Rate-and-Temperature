import pybamm

parameter_values = pybamm.ParameterValues("Chen2020")
TP1 = pybamm.Experiment(
    [
        "Discharge at 1C until 2.5 V",
        "Charge at C/3 until 4.2 V",
        "Hold at 4.2 V for 45 minutes",
        "Discharge at C/2 until 2.5 V",
        "Charge at 0.6667 C until 4.2V",
        "Hold at 4.2 V for 30 minutes",
        "Discharge at 0.6667 C until 2.5 V",
        "Charge at C/4 for 72 minutes"
    ]
)
model = pybamm.lithium_ion.DFN()
sim = pybamm.Simulation(model, experiment=TP1, parameter_values=parameter_values)
sim.solve()
sim.plot(
    [
        "Negative electrode potential [V]", 
        "Electrolyte concentration [mol.m-3]",
        "Voltage [V]",
        "Current [A]"
    ]
)


