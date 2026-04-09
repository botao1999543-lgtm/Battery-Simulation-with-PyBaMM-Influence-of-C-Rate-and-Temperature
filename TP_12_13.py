import pybamm

parameter_values = pybamm.ParameterValues("Chen2020")
parameter_values["Reference temperature [K]"] = 298.15
parameter_values["Ambient temperature [K]"] = 333.15
parameter_values["Initial temperature [K]"] = 333.15

options = {"thermal": "lumped"}

TP1 = pybamm.Experiment(
    [
        "Discharge at 1C until 2.5 V",
        "Charge at 0.1 C until 3.8 V",
        "Charge at C/3 until 4.2 V",
        "Hold at 4.2 V for 45 minutes",
        "Discharge at C/2 until 2.5 V",
        "Charge at 0.6667 C until 4.2V",
        "Hold at 4.2 V for 30 minutes",
        "Discharge at 0.6667 C until 2.5 V",
        "Charge at C/4 for 72 minutes"
    ]
)

TP12 = pybamm.Experiment(
    [
        "Discharge at 1C until 2.5 V",
        "Charge at 0.125 C until 3.8 V",
        "Charge at C/3 until 4.2 V",
        "Hold at 4.2 V for 45 minutes",
        "Discharge at C/2 until 2.5 V",
        "Charge at 0.6667 C until 4.2V",
        "Hold at 4.2 V for 30 minutes",
        "Discharge at 0.6667 C until 2.5 V",
        "Charge at C/4 for 72 minutes"
    ]
)

TP13 = pybamm.Experiment(
    [
        "Discharge at 1C until 2.5 V",
        "Charge at 0.2 C until 3.8 V",
        "Charge at C/3 until 4.2 V",
        "Hold at 4.2 V for 45 minutes",
        "Discharge at C/2 until 2.5 V",
        "Charge at 0.6667 C until 4.2V",
        "Hold at 4.2 V for 30 minutes",
        "Discharge at 0.6667 C until 2.5 V",
        "Charge at C/4 for 72 minutes"
    ]
)

model = pybamm.lithium_ion.DFN(options=options)
sim1 = pybamm.Simulation(model, experiment=TP1, parameter_values=parameter_values)
sim2 = pybamm.Simulation(model, experiment=TP12, parameter_values=parameter_values)
sim3 = pybamm.Simulation(model, experiment=TP13, parameter_values=parameter_values)

sol1 = sim1.solve()
sol2 = sim2.solve()
sol3 = sim3.solve()

pybamm.dynamic_plot(
    [sol1, sol2, sol3],
    labels=["TP1", "TP12","TP13"],
    output_variables=[
        "Voltage [V]",
        "Current [A]",
        "Negative electrode potential [V]",
        "Electrolyte concentration [mol.m-3]",
        "Cell temperature [K]"
    ]
)
