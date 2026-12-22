"""Three countries, one forest atlas series."""

from collections import Counter, defaultdict
from math import isfinite


def cells(data, *names):
    """Yield row, column and aligned values. Null values are preserved."""
    layers = [data[name] for name in names]
    rows = len(layers[0])
    cols = len(layers[0][0]) if rows else 0
    if not cols or any(len(a) != rows or any(len(r) != cols for r in a) for a in layers):
        raise ValueError("Expected nonempty rectangular grids of equal size")
    for r in range(rows):
        for c in range(cols):
            yield r, c, tuple(a[r][c] for a in layers)


def hectares(data):
    size = data["cell_m"]
    if not isfinite(size) or size <= 0:
        raise ValueError("Provide the positive cell width in metres")
    return size ** 2 / 10000


def analyze(data):
    unit = hectares(data)
    groups = defaultdict(Counter)
    skipped = Counter()
    for _,_,(reg,a,b,c) in cells(data,"region","y2000","y2005","y2010"):
        if reg is None:
            continue
        if None in (a,b,c):
            skipped[reg] += 1
            continue
        if not {a,b,c} <= {0,1}:
            raise ValueError("Use binary masks")
        groups[reg]["".join(str(int(v)) for v in (a,b,c))] += 1
    out = {}
    for region in sorted(groups.keys() | skipped.keys()):
        counts = groups[region]
        forest = [sum(n for k,n in counts.items() if k[i]=="1")*unit for i in range(3)]
        out[region] = dict(forest_ha=forest,net_change_ha=round(forest[2]-forest[0],6),
                           trajectories_ha={k:v*unit for k,v in sorted(counts.items())},
                           omitted_ha=skipped[region]*unit)
    return out

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
