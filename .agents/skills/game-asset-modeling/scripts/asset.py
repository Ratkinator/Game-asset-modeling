"""Blender 4.1 helpers. All operations target explicitly supplied objects."""
import math
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector


def loft(collection, name, rings, material, sides=12):
    """Sweep elliptical sections (x,y,z,radius_a,radius_b) along a curved spine."""
    rings = list(rings)
    if len(rings) < 2 or sides < 3 or any(min(r[3:]) <= 0 for r in rings):
        raise ValueError("Need two or more positive sections and at least three sides")
    centers = [Vector(r[:3]) for r in rings]
    if any((a-b).length < 1e-6 for a,b in zip(centers, centers[1:])):
        raise ValueError("Repeated center")
    verts, faces = [], [tuple(reversed(range(sides)))]
    axis = Vector((1,0,0))
    for i, p in enumerate(centers):
        t = centers[min(i+1,len(centers)-1)] - centers[max(0,i-1)]
        if t.length < 1e-6:
            raise ValueError("Spine reverses direction")
        t.normalize()
        axis = axis - t * axis.dot(t)
        if axis.length < 1e-5:
            axis = t.orthogonal()
        axis.normalize()
        other = t.cross(axis)
        a,b = rings[i][3:]
        for j in range(sides):
            angle = math.tau*j/sides
            verts.append(p + axis*(a*math.cos(angle)) + other*(b*math.sin(angle)))
            if i:
                k = (i-1)*sides+j
                n = (i-1)*sides+(j+1)%sides
                faces.append((k,n,n+sides,k+sides))
    faces.append(tuple(range(len(verts)-sides,len(verts))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj


def audit(objects):
    """Count evaluated triangles and flag common mesh defects."""
    graph = bpy.context.evaluated_depsgraph_get()
    rows = {}
    for obj in objects:
        if obj.type != 'MESH':
            continue
        bm = bmesh.new()
        try:
            bm.from_object(obj, graph)
            rows[obj.name] = dict(
                triangles=sum(len(f.verts)-2 for f in bm.faces),
                open_or_nonmanifold=sum(not e.is_manifold for e in bm.edges),
                zero_area=sum(f.calc_area() < 1e-12 for f in bm.faces),
                loose_vertices=sum(not v.link_faces for v in bm.verts),
                mirrored=obj.matrix_world.to_3x3().determinant() < 0,
                materials=len(obj.material_slots))
        finally:
            bm.free()
    return rows


def export(objects, path):
    """Export visible selected scope only. Restore previous selection."""
    path = Path(path).resolve()
    objects = list(objects)
    ctx = bpy.context
    if path.exists():
        raise FileExistsError(path)
    if ctx.mode != 'OBJECT' or not objects or path.suffix not in ('.glb','.fbx'):
        raise ValueError("Use Object mode, explicit objects and .glb or .fbx")
    previous, active = list(ctx.selected_objects), ctx.view_layer.objects.active
    try:
        for obj in previous:
            obj.select_set(False)
        for obj in objects:
            obj.select_set(True)
        if set(ctx.selected_objects) != set(objects):
            raise ValueError("Check visibility and selection locks")
        ctx.view_layer.objects.active = objects[0]
        if path.suffix == '.glb':
            result = bpy.ops.export_scene.gltf(filepath=str(path), use_selection=True,
                export_format='GLB', export_animations=False)
        else:
            result = bpy.ops.export_scene.fbx(filepath=str(path), use_selection=True,
                bake_anim=False, add_leaf_bones=False, axis_forward='-Z', axis_up='Y')
        if 'FINISHED' not in result or not path.is_file() or not path.stat().st_size:
            raise RuntimeError("Export failed")
    finally:
        for obj in list(ctx.selected_objects):
            obj.select_set(False)
        for obj in previous:
            obj.select_set(True)
        ctx.view_layer.objects.active = active
