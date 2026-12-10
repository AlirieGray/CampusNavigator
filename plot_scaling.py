import csv
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
with (ROOT/'scaling_results.csv').open() as f:
    rows = list(csv.DictReader(f))
for density in('sparse','dense'):
    plt.figure(figsize=(8,5))
    for name in ('dijkstra','dijkstra_array'):
        selected = [r for r in rows if r['density']==density and
                    r['algorithm']==name and r ['status']=='pass']
        if selected:
            plt.plot([int(r['vertices']) for r in selected],
                     [float(r['median_ms']) for r in selected],
                     marker='o',label=name)
    plt.xlabel('Vertices')
    plt.ylabel('Median runtime (ms)')
    plt.title('Dijkstra scaling: '+density+' graphs')
    plt.legend()
    plt.tight_layout()
    plt.savefig(ROOT/('scaling_'+density+'.png'),dpi=180)
    plt.close()
print('Saved scaling charts (passing implementations only)')