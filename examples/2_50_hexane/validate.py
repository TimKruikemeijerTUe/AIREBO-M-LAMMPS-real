#!/usr/bin/env python

# Copyright (c) 2026 Tim

from typing import TYPE_CHECKING

import matplotlib.pyplot as plt
import numpy as np
from lammps_logfile import read_log
from pandas.core.frame import DataFrame

if TYPE_CHECKING:
    from pandas import DataFrame, Series

plt.rcParams["figure.facecolor"] = "none"
plt.rcParams["savefig.bbox"] = "tight"
plt.rcParams["savefig.pad_inches"] = "0.1"
plt.rcParams["savefig.dpi"] = "300"


def main():
    path_real = "metal.log"
    path_metal = "real.log"

    EV_TO_KCAL = 23.060547830619
    ATM_TO_BAR = 1.01325

    metal: DataFrame = read_log(path_real)
    real: DataFrame = read_log(path_metal)

    step: Series = metal[("Step")]

    # Energy quantities
    quantities: list[str] = ["PotEng", "KinEng", "TotEng", "Fmax"]

    print("=== Energy equivalence")

    for q in quantities:
        m: Series = (metal[q]) * EV_TO_KCAL
        r: Series = real[q]

        rel_err = (r - m) / np.abs(m)

        print(f"{q}")
        print(f"    mean rel err : {np.mean(rel_err): .3e}")
        print(f"    std rel err  : {np.std(rel_err): .3e}")
        print(f"    max rel err  : {np.max(np.abs(rel_err)): .3e}")

        plt.plot(step, rel_err)
        plt.axhline(0, color="k", ls="--")
        plt.xlabel("Step")
        plt.ylabel("Relative error")
        plt.title(q)
        plt.tight_layout()
        plt.savefig(f"{q}.png")
        plt.close()

    # Temperature
    Tm: Series = metal["Temp"]
    Tr: Series = real["Temp"]

    dT: Series = Tr - Tm

    print("=== Temperature")
    print(f"mean ΔT = {np.mean(dT):.6f} K")
    print(f"max  ΔT = {np.max(np.abs(dT)):.6f} K")
    print(f"mean relative ΔT = {np.mean(dT / Tm):.3e}")

    plt.plot(step, Tm, label="metal")
    plt.plot(step, Tr, label="real", alpha=0.7)
    plt.xlabel("Step")
    plt.ylabel("Temperature (K)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("temperature.png")
    plt.close()

    # Pressure
    Pm: Series = metal["Press"]  # bar
    Pr: Series = real["Press"]  # atm

    Pr_bar: Series = Pr * ATM_TO_BAR

    dP: Series = Pr_bar - Pm

    print("=== Pressure")
    print(f"mean ΔP = {np.mean(dP):.3f} bar")
    print(f"RMSE ΔP = {np.sqrt(np.mean(dP**2)):.3f} bar")

    plt.plot(step, Pm, label="metal")
    plt.plot(step, Pr_bar, label="real", alpha=0.7)
    plt.xlabel("Step")
    plt.ylabel("Pressure (bar)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("pressure.png")
    plt.close()

    # Summary metric
    pot_rel = ((real["PotEng"] - metal["PotEng"]) * EV_TO_KCAL) / np.abs(
        (metal["PotEng"]) * EV_TO_KCAL,
    )

    tot_rel = ((real["TotEng"] - metal["TotEng"]) * EV_TO_KCAL) / np.abs(
        (metal["TotEng"]) * EV_TO_KCAL,
    )

    print("=== Validation summary")
    print(f"PE RMS relative error   : {np.sqrt(np.mean(pot_rel**2)):.3e}")
    print(f"Etot RMS relative error : {np.sqrt(np.mean(tot_rel**2)):.3e}")


if __name__ == "__main__":
    main()
