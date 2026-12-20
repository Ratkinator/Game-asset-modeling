"""Run only in a fresh background Blender process."""
import bpy, tempfile, runpy
from pathlib import Path

assert bpy.app.background
api = runpy.run_path(str(Path(__file__).with_name('asset.py')))
c = bpy.context.scene.collection
mat = bpy.data.materials.new("Copper")
parts = [api['loft'](c, name, [(x,0,0,.2,.3),(x,0,1,.3,.2),(x+.2,0,2,.1,.1)], mat, 8)
         for x,name in enumerate(('Left','Right'))]
rows = api['audit'](parts)
print(rows)
assert len(rows)==2 and all(r['triangles']==44 and not r['open_or_nonmanifold']
                            and not r['zero_area'] for r in rows.values())
with tempfile.TemporaryDirectory() as folder:
    for ext in ('glb','fbx'):
        path = Path(folder)/('check.'+ext)
        before = set(bpy.context.selected_objects)
        api['export'](parts,path)
        assert before == set(bpy.context.selected_objects)
        old = set(bpy.data.objects)
        importer = bpy.ops.import_scene.gltf if ext=='glb' else bpy.ops.import_scene.fbx
        importer(filepath=str(path))
        meshes = [o for o in set(bpy.data.objects)-old if o.type=='MESH']
        assert len(meshes)==2 and sum(r['triangles'] for r in api['audit'](meshes).values())==88
        print(ext, 'round trip OK')
