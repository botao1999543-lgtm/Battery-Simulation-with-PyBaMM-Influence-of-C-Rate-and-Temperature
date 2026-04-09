import pybamm

parameter_values34 = pybamm.ParameterValues("Chen2020")
parameter_values34["Reference temperature [K]"] = 298.15
parameter_values34["Ambient temperature [K]"] = 307.15  # 34°C
parameter_values34["Initial temperature [K]"] = 307.15

# TP10
parameter_values45 = pybamm.ParameterValues("Chen2020")
parameter_values45["Reference temperature [K]"] = 298.15
parameter_values45["Ambient temperature [K]"] = 318.15  # 45°C
parameter_values45["Initial temperature [K]"] = 318.15

# TP11
parameter_values60 = pybamm.ParameterValues("Chen2020")
parameter_values60["Reference temperature [K]"] = 298.15
parameter_values60["Ambient temperature [K]"] = 333.15  # 60°C
parameter_values60["Initial temperature [K]"] = 333.15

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

TP8 = pybamm.Experiment(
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

TP9 = pybamm.Experiment(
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

TP10 = pybamm.Experiment(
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

TP11 = pybamm.Experiment(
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
sim1 = pybamm.Simulation(model, experiment=TP1, parameter_values=parameter_values34)
sim2 = pybamm.Simulation(model, experiment=TP8, parameter_values=parameter_values34)
sim3 = pybamm.Simulation(model, experiment=TP9, parameter_values=parameter_values34)
sim4 = pybamm.Simulation(model, experiment=TP10, parameter_values=parameter_values45)
sim5 = pybamm.Simulation(model, experiment=TP11, parameter_values=parameter_values45)
sim6 = pybamm.Simulation(model, experiment=TP12, parameter_values=parameter_values60)
sim7 = pybamm.Simulation(model, experiment=TP13, parameter_values=parameter_values60)


sol1 = sim1.solve()
sol2 = sim2.solve()
sol3 = sim3.solve()
sol4 = sim4.solve()
sol5 = sim5.solve()
sol6 = sim6.solve()
sol7 = sim7.solve()

pybamm.dynamic_plot(
    [sol1, sol2, sol3, sol4, sol5, sol6, sol7],
    labels=["TP1", "TP8","TP9","TP10","TP11","TP12","TP13"],
    output_variables=[
        "Voltage [V]",
        "Current [A]",
        "Negative electrode potential [V]",
        "Electrolyte concentration [mol.m-3]",
        "Cell temperature [K]"
    ]
)
