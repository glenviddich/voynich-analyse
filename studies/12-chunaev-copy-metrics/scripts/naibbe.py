"""Naibbe-Chiffre (Greshko, Cryptologia 50(6) 2026, doi 10.1080/01611194.2025.2566408), nachgebaut aus Tab. 1–4 und Abschn. 2.
Tabellen: naibbe_tabellen.json (aus dem epub gelesen; Pfad per NAIBBE_TAB).
- Klartext: Kleinbuchstaben ohne Diakritika/Ziffern/Satzzeichen/Leerzeichen; Alphabet 23 Buchstaben (j->i, k->c, w->u).
- Standard-Neuaufteilung: zwei Wuerfel; linker ungerade -> Unigramm, gerade -> Bigramm; Pasch 1-1 -> Bigramm (47,2/52,8 %).
- Tabellenwahl je Buchstabe per Karte: 52er-Deck alpha 20/52, beta1-3 je 8/52, gamma1-2 je 4/52 (78er: 28,14,11,11,7,7 von 78).
- Unigramm -> 'uni', Bigramm -> 'pre' (1. Buchstabe) + 'suf' (2. Buchstabe), Tabellen je Buchstabe unabhaengig gezogen.
- Mehrdeutigkeit: Bigramm-Chiffrat, das einem Unigramm-Wort gleicht, wird neu gezogen (Abschn. 2.5)."""
import os, json, random, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.environ.get('NAIBBE_TAB', os.path.join(HERE, 'naibbe_tabellen.json'))))
NAMES = ['a', 'b1', 'b2', 'b3', 'g1', 'g2']
DECK = {52: [20, 8, 8, 8, 4, 4], 78: [28, 14, 11, 11, 7, 7]}
UNIS = set(T[n][L]['uni'] for n in NAMES for L in T[n])

def plain(words):
    s = unicodedata.normalize('NFD', ''.join(words).lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z')
    return s.replace('j', 'i').replace('k', 'c').replace('w', 'u').upper()

def respace(s, rnd):
    out = []; i = 0
    while i < len(s):
        d1, d2 = rnd.randint(1, 6), rnd.randint(1, 6)
        two = (d1 % 2 == 0) or (d1 == 1 and d2 == 1)
        if two and i+1 < len(s): out.append(s[i:i+2]); i += 2
        else: out.append(s[i]); i += 1
    return out

def encrypt(grams, rnd, deck=52):
    w = DECK[deck]; out = []
    tab = lambda: rnd.choices(NAMES, w)[0]
    for g in grams:
        if len(g) == 1: out.append(T[tab()][g]['uni']); continue
        for _ in range(50):
            c = T[tab()][g[0]]['pre'] + T[tab()][g[1]]['suf']
            if c not in UNIS: break
        out.append(c)
    return out

def ciphertext(words, n_tokens, seed=0, deck=52):
    rnd = random.Random(seed); s = plain(words)
    toks = encrypt(respace(s, rnd), rnd, deck)
    return toks[:n_tokens]

if __name__ == '__main__':
    rnd = random.Random(1)
    print(encrypt(['AR', 'M', 'AV', 'I', 'R', 'UM', 'QU', 'E', 'CA', 'N', 'O'], rnd))
