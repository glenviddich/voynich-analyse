"""Anlaut-/Auslautklassen wie bilder/skripte/bcommon.py (dort mit ZL-Ladevorgang beim Import, hier ohne)."""
def anlaut(w):
    for p in ('ot','ok'):
        if w.startswith(p): return p
    if w.startswith('o'): return 'o+'
    if w.startswith('y'): return 'y'
    if w.startswith(('ch','sh')): return 'ch/sh'
    if w.startswith('d'): return 'd'
    if w.startswith('s'): return 's'
    return 'R'
def auslaut(w):
    if w.endswith('dy'): return 'dy'
    if w.endswith('y'): return 'y'
    if w.endswith(('al','ar','am')): return 'al/ar/am'
    if w.endswith(('ol','or')): return 'ol/or'
    if w.endswith(('aiin','ain')): return 'aiin/ain'
    return 'R'
