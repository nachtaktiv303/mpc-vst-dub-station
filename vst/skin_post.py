#!/usr/bin/env python3
"""Run by the port builder after the skin is built: python3 skin_post.py <skin folder>.
Q-Link banks follow the screen rows on the MPC Live III (Bank Direction RowTopDown, Q13-16 = top row), in the
order of the controls on the page (SYNC first), instead of the generator's column banks. Fails if a page is missing."""
import json, os, sys
D = os.path.join(sys.argv[1], 'Plugin Skins')
here = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(here, 'params.json'))); P = P.get('params', P)
idx = {p['key']: i for i, p in enumerate(P)}
banks = {
    (1, 1): [['sync', 'time', 'feedback', 'fbfilter'], ['fbreso', 'width', 'delay', 'sat'],
             ['time2', 'feedback2', 'tone2', 'flanger'], ['width2', 'delay2', 'duck', 'mix']],
    (2, 1): [['size', 'reverb', 'damp', 'hipass'], ['drift', 'drive', 'warble', 'degrade']],
    (3, 1): [['noise', 'noisefilt', 'noisemod', 'crackle'], ['phzrate', 'phzdepth']],
}
def qmap(bs):
    q = {n: -1 for n in range(1, 17)}
    for b, keys in enumerate(bs):
        for i, k in enumerate(keys): q[13 - 4 * b + i] = idx[k]
    return {'Q-Link %d' % n: q[n] for n in range(1, 17)}
for f in ('Q-Links.json', 'Q-Links - 8by1.json'):
    d = json.load(open(os.path.join(D, f))); m = d['Screen Mode Q-Links']['map']
    assert {(e['Tab'], e['SubTab']) for e in m} == set(banks), 'unexpected Q-Link pages in ' + f
    for e in m:
        e['Q-Links'] = qmap(banks[e['Tab'], e['SubTab']]); e['Bank Direction'] = 'RowTopDown'
    d['Program Mode Q-Links'] = qmap(banks[1, 1])
    json.dump(d, open(os.path.join(D, f), 'w'), indent=4)
print('skin_post: Q-Links set to rows')
