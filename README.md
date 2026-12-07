# AIREBO-M unit conversion
Conversion of the [LAMMPS](https://github.com/lammps/lammps) AIREBO-M potential file CH.airebo-m from `metal` units to `real` units.

## Conversion
The only relevant difference between `metal` and `real` is the energy dimension.

These were converted using 1 eV = 23.060547830619 kcal/mol.

## Result
The resulting file is [CH.airebo-m.real.txt](CH.airebo-m.real.txt).

## Validation
Two validation systems were used:

1. Single methane molecule
2. Bulk (50 mols) liquid hexane

Validation was done using [CH.airebo-m.txt](CH.airebo-m.txt) instead of CH.airebo-m to make sure the local file was chosen.

Results of the validation are in [examples](examples). Some things have been removed from the log and submit script for privacy/security reasons.

## References
1. [Original AIREBO paper](https://www.doi.org/10.1063/1.481208)
```biblatex
@Article{Stuart2000,
  author       = {Stuart, Steven J. and Tutein, Alan B. and Harrison, Judith A.},
  date         = {2000-04},
  journaltitle = {The Journal of Chemical Physics},
  title        = {A reactive potential for hydrocarbons with intermolecular interactions},
  doi          = {10.1063/1.481208},
  issn         = {1089-7690},
  number       = {14},
  pages        = {6472--6486},
  volume       = {112},
  publisher    = {AIP Publishing},
}
```

2. [AIREBO-M improvement paper](https://www.doi.org/10.1063/1.4905549)
```biblatex
@Article{O’Connor2015,
  author       = {O’Connor, Thomas C. and Andzelm, Jan and Robbins, Mark O.},
  date         = {2015-01},
  journaltitle = {The Journal of Chemical Physics},
  title        = {{AIREBO-M}: a reactive model for hydrocarbons at extreme pressures},
  doi          = {10.1063/1.4905549},
  issn         = {1089-7690},
  number       = {2},
  volume       = {142},
  publisher    = {AIP Publishing},
}
```
