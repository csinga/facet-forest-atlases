# Three countries, one forest atlas series

Central Africa · FACET · 2000, 2005 and 2010

The FACET atlases document forest cover and change in the Democratic Republic of the Congo, Gabon and the Republic of the Congo.

I produced maps for the collaborative FACET program at OSFAC. We interpreted Landsat observations across three reference years and used field evidence to review forest classes. The national sheets retain local geography and the original design of the series. The code follows individual cells through all three dates, including loss followed by regrowth.

[![Democratic Republic of the Congo forest atlas](https://csinga.github.io/previews/facet-drc.jpg)](https://csinga.github.io/media/facet-drc.jpg)

[Portfolio study](https://csinga.github.io/projects/facet/) · [Plate 1](https://csinga.github.io/media/facet-drc.jpg) · [Plate 2](https://csinga.github.io/media/facet-gabon.jpg) · [Plate 3](https://csinga.github.io/media/facet-congo.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The DRC sample has equal start and end areas, yet all three pixels changed state during the decade.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python trajectories.py
python trajectories.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](trajectories.py) · [Tests](test_trajectories.py)

## How it works

Use three binary forest masks and a region grid in the same projection. Forest is 1 and other cover is 0. Every complete cell enters one of eight three-digit trajectories. A cell missing on any date is excluded from all three totals to retain comparable denominators.

## Interpretation and limits

A 101 trajectory indicates an observed return to mapped forest. It does not imply recovery of species composition or biomass. These binary examples cannot capture the full FACET class hierarchy.

Author · Cedric Singa
