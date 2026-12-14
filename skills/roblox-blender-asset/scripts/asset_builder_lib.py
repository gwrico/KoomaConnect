# asset_builder_lib.py — helper builder aset Roblox di Blender (dijalankan via Blender MCP)
# Cara pakai: simpan isi file ini ke Text datablock "asset_builder_lib.py" di .blend, lalu:
#   G={'__name__':'lib'}; exec(compile(bpy.data.texts['asset_builder_lib.py'].as_string(),'lib','exec'),G)
#   body=G['Acc'](); ... G['build_obj'](...); G['export_asset'](...)
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
import numpy as np

# ---------- Atlas region (4 kuadran 512x512) ----------
PAD = 0.01
REG = {'R0': (0.0, 0.0), 'R1': (0.5, 0.0), 'R2': (0.0, 0.5), 'R3': (0.5, 0.5)}  # mis. kayu, logam, emas, glow

def R(reg, u, v):
    """Lokal (u,v 0..1) di region -> UV atlas."""
    a = REG[reg]; u = min(max(u, 0), 1); v = min(max(v, 0), 1)
    return (a[0] + PAD + 0.48 * u, a[1] + PAD + 0.48 * v)

def fnormal(verts, fc):
    n = Vector((0, 0, 0))
    for i in range(len(fc)):
        a = Vector(verts[fc[i]]); b = Vector(verts[fc[(i + 1) % len(fc)]])
        n.x += (a.y - b.y) * (a.z + b.z); n.y += (a.z - b.z) * (a.x + b.x); n.z += (a.x - b.x) * (a.y + b.y)
    return n.normalized() if n.length > 1e-9 else n

class Acc:
    """Akumulator geometri: verts, faces, dan UV per sudut face."""
    def __init__(s): s.v = []; s.f = []; s.uv = []
    def add(s, verts, faces, uvs):
        o = len(s.v); s.v += [tuple(x) for x in verts]
        s.f += [[i + o for i in fc] for fc in faces]; s.uv += uvs

def uv_by_normal(verts, faces, reg, lo, hi, u=0.5):
    """Warna solid: face menghadap atas -> v tinggi (lebih terang)."""
    return [[R(reg, u, lo + (hi - lo) * (fnormal(verts, fc).z * 0.5 + 0.5))] * len(fc) for fc in faces]

# ---------- Primitif ----------
def chamfer_box(size, center, w):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    bmesh.ops.bevel(bm, geom=bm.verts[:] + bm.edges[:], offset=w, offset_type='OFFSET',
                    segments=1, profile=0.5, affect='EDGES')
    bm.verts.index_update()
    verts = [tuple(v.co + Vector(center)) for v in bm.verts]
    faces = [[v.index for v in f.verts] for f in bm.faces]
    bm.free(); return verts, faces

def lathe(profile, n, phase=0.0, cap_bottom=False, cap_top=False):
    """Benda putar (gagang, cincin, pommel). profile=[(radius,z),...] z naik.
    info[i] = [(s_keliling 0..1, index_profil)] per sudut, untuk UV periodik."""
    verts = []; faces = []; info = []
    for (r, z) in profile:
        for j in range(n):
            a = phase + 2 * math.pi * j / n; verts.append((r * math.cos(a), r * math.sin(a), z))
    for k in range(len(profile) - 1):
        for j in range(n):
            j2 = (j + 1) % n
            faces.append([k * n + j, k * n + j2, (k + 1) * n + j2, (k + 1) * n + j])
            info.append([(j / n, k), ((j + 1) / n, k), ((j + 1) / n, k + 1), (j / n, k + 1)])
    if cap_bottom: faces.append(list(reversed(range(n)))); info.append(None)
    if cap_top:
        L = len(profile) - 1; faces.append([L * n + j for j in range(n)]); info.append(None)
    return verts, faces, info

def stud(center, normal, tangent, half, h, uv_side, uv_top, emb=0.04, top_ratio=0.7, mid=0.5):
    """Stud kotak ber-chamfer (18 tris), alas tertanam emb agar tak ada celah."""
    Z = Vector(normal).normalized(); X = Vector(tangent); X = (X - Z * X.dot(Z)).normalized(); Y = Z.cross(X)
    M = Matrix((X, Y, Z)).transposed()
    rings = [(half, -emb), (half, h * mid), (half * top_ratio, h)]
    verts = [tuple(Vector(center) + M @ Vector((sx * r, sy * r, z)))
             for r, z in rings for sx, sy in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
    faces = []
    for ri in range(2):
        for i in range(4):
            a = ri * 4 + i; b = ri * 4 + (i + 1) % 4; faces.append([a, b, b + 4, a + 4])
    faces.append([8, 9, 10, 11])
    return verts, faces, [[uv_side] * 4] * 8 + [[uv_top] * 4]

def bez(Q, t):
    """Cubic Bezier untuk kurva 2D (Vector)."""
    mt = 1 - t; return Q[0] * mt ** 3 + Q[1] * 3 * mt * mt * t + Q[2] * 3 * mt * t * t + Q[3] * t ** 3

def sweep_two_curves(T_P, B_P, prof, dfun, n_rings, mirror_x=1, glow_segs=(), uvf=None):
    """Bentuk lengkung (bilah/sayap/tanduk): penampang 'prof' [(f,k)] direntang antara
    kurva atas T dan bawah B; f=0 di T, f=1 di B; offset Y = k*dfun(t). Ujung berakhir di titik.
    Mengembalikan (verts, faces_normal, uv_normal, faces_glow, uv_glow)."""
    NP = len(prof); ts = [0.965 * (i / (n_rings - 1)) ** 0.95 for i in range(n_rings)]
    verts = []
    for t in ts:
        T = bez(T_P, t); B = bez(B_P, t); d = dfun(t)
        for fr, k in prof:
            p = T.lerp(B, fr); verts.append((mirror_x * p.x, k * d, p.y))
    tp = bez(T_P, 1.0); verts.append((mirror_x * tp.x, 0.0, tp.y)); TIP = len(verts) - 1
    nf = []; nu = []; gf = []; gu = []
    for i in range(n_rings):
        for j in range(NP):
            j2 = (j + 1) % NP; g = j in glow_segs
            if i < n_rings - 1:
                fc = [i * NP + j, i * NP + j2, (i + 1) * NP + j2, (i + 1) * NP + j]
                cu = [uvf(g, ts[i], prof[j][0]), uvf(g, ts[i], prof[j2][0]),
                      uvf(g, ts[i + 1], prof[j2][0]), uvf(g, ts[i + 1], prof[j][0])]
            else:
                fc = [i * NP + j, i * NP + j2, TIP]
                cu = [uvf(g, ts[i], prof[j][0]), uvf(g, ts[i], prof[j2][0]),
                      uvf(g, 1.0, (prof[j][0] + prof[j2][0]) / 2)]
            if mirror_x < 0: fc = fc[::-1]; cu = cu[::-1]
            (gf if g else nf).append(fc); (gu if g else nu).append(cu)
    return verts, nf, nu, gf, gu

# ---------- Tekstur ----------
def new_atlas(name, px):
    """px: numpy (512,512,4) float sRGB, baris 0 = bawah."""
    old = bpy.data.images.get(name)
    if old: bpy.data.images.remove(old)
    img = bpy.data.images.new(name, px.shape[1], px.shape[0], alpha=False)
    img.pixels.foreach_set(px.astype(np.float32).ravel()); img.pack()
    return img

def mk_mat(name, img, emit=0.0, rough=0.5):
    old = bpy.data.materials.get(name)
    if old: bpy.data.materials.remove(old)
    mt = bpy.data.materials.new(name)
    try:
        if not mt.node_tree: mt.use_nodes = True
    except Exception: pass
    nt = mt.node_tree; bsdf = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.location = (-400, 200)
    nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color']); bsdf.inputs['Roughness'].default_value = rough
    if emit > 0:
        nt.links.new(tex.outputs['Color'], bsdf.inputs['Emission Color'])
        bsdf.inputs['Emission Strength'].default_value = emit
    return mt

# ---------- Objek ----------
def build_obj(name, acc, mat, coll=None, smooth_angle=40):
    coll = coll or bpy.context.scene.collection
    old = bpy.data.objects.get(name)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    me = bpy.data.meshes.new(name); me.from_pydata(acc.v, [], acc.f)
    uvl = me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for k, li in enumerate(p.loop_indices): uvl.data[li].uv = acc.uv[p.index][k]
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth_angle))
    return ob

def preview_lights():
    sc = bpy.context.scene
    w = sc.world or bpy.data.worlds.new('World'); sc.world = w
    try:
        if not w.node_tree: w.use_nodes = True
    except Exception: pass
    bg = [n for n in w.node_tree.nodes if n.type == 'BACKGROUND'][0]
    bg.inputs[0].default_value = (0.32, 0.32, 0.36, 1); bg.inputs[1].default_value = 1.0
    coll = bpy.data.collections.get('Preview_Lights') or bpy.data.collections.new('Preview_Lights')
    if coll.name not in sc.collection.children: sc.collection.children.link(coll)
    for nm, en, rot, col in (('Preview_Key', 3.5, (50, 10, -35), (1, 1, 1)),
                             ('Preview_Fill', 1.2, (60, 0, 140), (0.85, 0.88, 1.0)),
                             ('Preview_Rim', 2.0, (-40, 0, 180), (1, 1, 1))):
        if nm in bpy.data.objects: continue
        d = bpy.data.lights.new(nm, 'SUN'); d.energy = en; d.color = col
        o = bpy.data.objects.new(nm, d); coll.objects.link(o); o.rotation_euler = [math.radians(a) for a in rot]
    sc.view_settings.view_transform = 'Standard'

def look_target(name='TMP_Target', loc=(0, 0, 0), half=(0.8, 0.6, 0.6)):
    """Target zoom untuk tool look (edge tak terlihat, bounding box > 0). Hapus setelah dipakai."""
    old = bpy.data.objects.get(name)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(-h for h in half), tuple(half)], [(0, 1)], [])
    o = bpy.data.objects.new(name, me); o.location = loc; bpy.context.scene.collection.objects.link(o)
    return o

# ---------- Ekspor ----------
def export_asset(name, folder, objects, atlas_img=None, blend=True):
    """Ekspor FBX (Roblox) + GLB + PNG atlas (+ .blend). objects = list objek mesh."""
    os.makedirs(folder, exist_ok=True)
    if atlas_img:
        atlas_img.filepath_raw = os.path.join(folder, name + '_Atlas.png'); atlas_img.file_format = 'PNG'; atlas_img.save()
    bpy.ops.object.select_all(action='DESELECT')
    for o in objects: o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(folder, name + '.fbx'), use_selection=True, object_types={'MESH'},
        apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y',
        mesh_smooth_type='FACE', use_triangles=True, add_leaf_bones=False, bake_anim=False,
        path_mode='COPY', embed_textures=True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(folder, name + '.glb'), use_selection=True,
        export_format='GLB', export_yup=True, export_apply=True, export_animations=False)
    if blend:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, name + '.blend'))
    report = {}
    for o in objects:
        report[o.name] = sum(len(p.vertices) - 2 for p in o.data.polygons)
    return report
