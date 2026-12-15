"""Import the assembly as independent meshes into a NEW Fusion design.
Only reads the supplied assembly STLs. No cloud save or document closure.
"""
import os
import adsk.core as C
import adsk.fusion as F

def run(context):
    folder = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Assembly'))
    names = ['Deck','Guide','MotorPlate','Gear54','Gear18','Thrust','Output','REF_Motor',
             'REF_Shaft','REF_Retainer','Socket','Cap','Cup','Tray','REF_XIAO','Shell']
    paths = [os.path.join(folder, name+'.stl') for name in names]
    if not all(os.path.isfile(p) for p in paths):
        raise FileNotFoundError('Generate Assembly first with world.py')
    app = C.Application.get()
    app.documents.add(C.DocumentTypes.FusionDesignDocumentType)
    design = F.Design.cast(app.activeProduct)
    design.designType = F.DesignTypes.DirectDesignType
    root = design.rootComponent
    for name, path in zip(names, paths):
        occurrence = root.occurrences.addNewComponent(C.Matrix3D.create())
        component = occurrence.component
        component.name = name
        mesh = component.meshBodies.add(path, F.MeshUnits.MillimeterMeshUnit).item(0)
        mesh.name = name
        occurrence.isLightBulbOn = name not in ['Shell','REF_XIAO','Tray']
        print(name, mesh.boundingBox.minPoint.asArray(), mesh.boundingBox.maxPoint.asArray())
    app.activeViewport.fit()
    app.activeViewport.refresh()
    print('RigSwitch module components',root.occurrences.count)
