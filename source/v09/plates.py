"""Build fit plates and an individual replacement cap in Print/ using RigSwitch's neutral 3MF writer."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'v07'))
import output
import numpy as np
from mounts import OUT

plates = {
    'MagnetCap420': [['MagnetCap420']],
    'Encoder09': [['EncoderBridge', 'EncoderPost', 'EncoderPost', 'MagnetCap420']],
    'Controller09': [['ControllerBase', 'ControllerLid']],
}
for name, rows in plates.items():
    for part in set(sum(rows, [])):
        tri = output.load(OUT / (part+'.stl'))
        pts = np.asarray(tri).reshape(-1,3)
        assert np.allclose(pts.min(axis=0)[:2], 0) or part == 'MagnetCap420'
        assert np.isclose(pts[:,2].min(), 0)
        mesh = np.asarray(tri) - pts.min(axis=0)
        output.meshes[part] = ([tuple(map(tuple,t)) for t in mesh],np.ptp(pts,axis=0))
    output.plate(name, rows)
