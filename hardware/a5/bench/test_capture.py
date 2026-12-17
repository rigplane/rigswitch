# SPDX-License-Identifier: CERN-OHL-S-2.0
from capture import verify


def cycle():
    yield 'boot'
    yield 'RS56 t=1 link=0 key=-1 angle=-1 released=0 travel=0 electrical=0'
    for i, k in enumerate([0, 1, 0, 2, 0, 4, 0, 8, 0, 16, 0, 32, 0, 0, 0]):
        yield (f'log RS56 t={500+i*500} link=1 key={k} angle={10 if i==0 else 410} '
               f'released={i//2 if i<12 else 6} travel={0 if i==0 else 400} electrical={int(i>=12)}')


s = list(cycle())
assert verify(s)['cycle_ms'] == 7000
for bad in [s[:-1], s[4:], s[:4] + s[5:], s[:6] + s, s[:6] + ['RS56 t=bad'] + s[6:],
            *[s[:5] + [s[5].replace(a, b)] + s[6:] for a, b in [
                ('link=1','link=0'), ('angle=410','angle=-1'), ('t=2000','t=200'),
                ('key=2','key=1'), ('t=2000','t=5010'), ('electrical=0','electrical=1')]]]:
    try:
        verify(bad)
    except ValueError:
        continue
    raise AssertionError('invalid trace accepted')
print('Station capture and fault injection passed')
