"""P2-Zusatz (beschreibend, nach Kontrollen): Trägt die Fuge auch ohne Zeilenanfänge? Hand 1, zulässige Stämme wie P2,
nur Vorkommen mit Vorwort (Position != 1); Null wie P2 (o innerhalb Stamm×Seite permutiert)."""
import numpy as np
from p2_lines import *; from p2core import *
rng=np.random.default_rng(SEED+6)
Te,_=eligible(table(lines('1'),vdecomp)); Tm=[t for t in Te if t['fuge']!='^']
r=analyse(Tm,rng,factors=('fuge','position'))
save('p2_zusatz.json',r); print(r)
