"""Chat modélisé par squelette + modificateur Skin, fourrure, rendu test d'une image.

Lancer : Blender -b -P outils/chat_skin.py -- <dossier projet> <sortie.png> [échantillons]
HDRI : assets/brown_photostudio_03_2k.hdr, Poly Haven CC0 (polyhaven.com/a/brown_photostudio_03), non versionné.
"""
import bpy, bmesh, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
PROJET, SORTIE = argv[0], argv[1]
ECH = int(argv[2]) if len(argv) > 2 else 32

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "GPU"
pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "METAL"; pr.get_devices()
for d in pr.devices: d.use = True
sc.cycles.samples = ECH; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)

# ---------- monde ----------
w = bpy.data.worlds.new("Monde"); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(os.path.join(PROJET, "assets", "brown_photostudio_03_2k.hdr"))
bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 0.85
o = nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(env.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], o.inputs[0])

def mat(nom, c, r=0.6, sheen=0.0):
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = r
    if sheen: b.inputs["Sheen Weight"].default_value = sheen
    return m

# ---------- squelette du chat assis (vue de face = +Y) ----------
# chaque point : (nom, position, rayon de peau x, rayon y)
P = {
    "bassin":   ((0, -0.06, 0.09), 0.105, 0.11),
    "dos":      ((0, -0.02, 0.16), 0.088, 0.082),
    "torse":    ((0, 0.03, 0.215), 0.088, 0.08),
    "cou":      ((0, 0.05, 0.26), 0.072, 0.066),
    "epauleG":  ((-0.046, 0.07, 0.15), 0.038, 0.038), "epauleD": ((0.046, 0.07, 0.15), 0.038, 0.038),
    "coudeG":   ((-0.043, 0.095, 0.08), 0.028, 0.028), "coudeD": ((0.043, 0.095, 0.08), 0.028, 0.028),
    "piedAvG":  ((-0.043, 0.125, 0.018), 0.033, 0.026), "piedAvD": ((0.043, 0.125, 0.018), 0.033, 0.026),
    "cuisseG":  ((-0.075, -0.04, 0.07), 0.055, 0.06), "cuisseD": ((0.075, -0.04, 0.07), 0.055, 0.06),
    "piedArG":  ((-0.07, 0.04, 0.018), 0.03, 0.028), "piedArD": ((0.07, 0.04, 0.018), 0.03, 0.028),
}
QUEUE = [(math.sin(k * 0.9) * 0.15 + 0.02, -0.14 - math.cos(k * 0.9) * 0.02 + k * 0.06, 0.02 + 0.004 * k) for k in range(1, 7)]
ARETES = [("bassin", "dos"), ("dos", "torse"), ("torse", "cou"),
          ("torse", "epauleG"), ("torse", "epauleD"), ("epauleG", "coudeG"), ("epauleD", "coudeD"),
          ("coudeG", "piedAvG"), ("coudeD", "piedAvD"), ("bassin", "cuisseG"), ("bassin", "cuisseD"),
          ("cuisseG", "piedArG"), ("cuisseD", "piedArD")]

me = bpy.data.meshes.new("ChatSkin"); obj = bpy.data.objects.new("Chat", me); sc.collection.objects.link(obj)
bm = bmesh.new(); idx = {}
for k, (co, rx, ry) in P.items():
    idx[k] = bm.verts.new(co)
prev = idx["bassin"]; qverts = []
for i, co in enumerate(QUEUE):
    v = bm.verts.new(co); bm.edges.new((prev, v)); prev = v; qverts.append(v)
for a, b in ARETES:
    bm.edges.new((idx[a], idx[b]))
bm.to_mesh(me); bm.free()
sk = obj.modifiers.new("Skin", "SKIN"); sk.use_smooth_shade = True
sub = obj.modifiers.new("Lisse", "SUBSURF"); sub.levels = 2; sub.render_levels = 3
names = list(P.keys())
for i, sv in enumerate(me.skin_vertices[0].data):
    if i < len(names):
        _, rx, ry = P[names[i]]; sv.radius = (rx, ry)
    else:
        t = (i - len(names)) / len(QUEUE); r = 0.022 * (1 - 0.5 * t); sv.radius = (r, r)
me.skin_vertices[0].data[names.index("bassin")].use_root = True

# ---------- fourrure tigrée ----------
peau = mat("Peau", lin("5d3e28"), 0.8); obj.data.materials.append(peau)
fur = bpy.data.materials.new("Fourrure"); fur.use_nodes = True
n = fur.node_tree.nodes; n.clear(); L = fur.node_tree.links
hb = n.new("ShaderNodeBsdfHairPrincipled"); hb.parametrization = "MELANIN"
hb.inputs["Roughness"].default_value = 0.32; hb.inputs["Radial Roughness"].default_value = 0.55
hb.inputs["Melanin Redness"].default_value = 0.78
tc = n.new("ShaderNodeTexCoord")
onde = n.new("ShaderNodeTexWave"); onde.wave_type = "BANDS"; onde.bands_direction = "Z"
onde.inputs["Scale"].default_value = 11; onde.inputs["Distortion"].default_value = 5; onde.inputs["Detail"].default_value = 3
rampe = n.new("ShaderNodeValToRGB"); e = rampe.color_ramp.elements
e[0].position, e[0].color = 0.42, (0.58, 0.58, 0.58, 1); e[1].position, e[1].color = 0.68, (0.9, 0.9, 0.9, 1)
sep = n.new("ShaderNodeSeparateXYZ")
avant = n.new("ShaderNodeMapRange"); avant.inputs["From Min"].default_value = 0.03; avant.inputs["From Max"].default_value = 0.09
bas = n.new("ShaderNodeMapRange"); bas.inputs["From Min"].default_value = 0.345; bas.inputs["From Max"].default_value = 0.27
mx = n.new("ShaderNodeMath"); mx.operation = "MULTIPLY"
mix = n.new("ShaderNodeMix"); mix.data_type = "FLOAT"; mix.inputs["B"].default_value = 0.1
out = n.new("ShaderNodeOutputMaterial")
L.new(tc.outputs["Object"], onde.inputs["Vector"]); L.new(onde.outputs["Fac"], rampe.inputs["Fac"])
L.new(tc.outputs["Object"], sep.inputs[0]); L.new(sep.outputs["Y"], avant.inputs["Value"]); L.new(sep.outputs["Z"], bas.inputs["Value"])
L.new(avant.outputs[0], mx.inputs[0]); L.new(bas.outputs[0], mx.inputs[1])
L.new(mx.outputs[0], mix.inputs["Factor"]); L.new(rampe.outputs["Color"], mix.inputs["A"])
L.new(mix.outputs["Result"], hb.inputs["Melanin"]); L.new(hb.outputs[0], out.inputs["Surface"])
obj.data.materials.append(fur)
ps = obj.modifiers.new("Poils", "PARTICLE_SYSTEM").particle_system.settings
ps.type = "HAIR"; ps.count = 14000; ps.hair_length = 0.016; ps.material = 2; ps.use_modifier_stack = True
ps.child_type = "INTERPOLATED"; ps.rendered_child_count = 40; ps.child_percent = 8
ps.root_radius = 0.0009; ps.tip_radius = 0.0; ps.radius_scale = 0.2
ps.roughness_1 = 0.003; ps.roughness_endpoint = 0.002; ps.clump_factor = 0.1
ps.render_step = 4; ps.hair_step = 4; ps.length_random = 0.3

# ---------- tête sculptée : sphère + bosses (museau, joues) et orbites creusées ----------
C = Vector((0, 0.075, 0.33)); RAY = Vector((0.1, 0.09, 0.085))
def d_(x, y, z): return Vector((x, y, z)).normalized()
BOSSES = [(d_(0, 0.9, -0.45), 0.03, 0.28), (d_(-0.2, 0.9, -0.42), 0.012, 0.15), (d_(0.2, 0.9, -0.42), 0.012, 0.15), (d_(-0.6, 0.6, -0.5), 0.014, 0.42), (d_(0.6, 0.6, -0.5), 0.014, 0.42),
          (d_(0, 0.35, 0.94), -0.006, 0.5)]
OEIL = [d_(s * 0.36, 0.88, 0.12) for s in (-1, 1)]
BOSSES += [(o, -0.011, 0.17) for o in OEIL]
def tete_pt(d):
    r = Vector((d.x * RAY.x, d.y * RAY.y, d.z * RAY.z))
    bosse = sum(amp * math.exp(-(d.angle(c) ** 2) / (2 * sg * sg)) for c, amp, sg in BOSSES)
    return C + r + d * bosse
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=96, ring_count=48, location=(0, 0, 0))
tete = bpy.context.object; tete.name = "Tete"
vg = tete.vertex_groups.new(name="densite")
NEZ = d_(0, 0.93, -0.22)
for v in tete.data.vertices:
    d = v.co.normalized(); v.co = tete_pt(d)
    w = 1.0
    for o in OEIL: w *= 1 - math.exp(-(d.angle(o) ** 2) / (2 * 0.11 ** 2))
    w *= 1 - math.exp(-(d.angle(NEZ) ** 2) / (2 * 0.06 ** 2))
    vg.add([v.index], max(0.0, w), "REPLACE")
bpy.ops.object.shade_smooth()
mt = tete.modifiers.new("Lisse", "SUBSURF"); mt.levels = 1; mt.render_levels = 1
tete.data.materials.append(peau); tete.data.materials.append(fur)
pt_ = tete.modifiers.new("Poils", "PARTICLE_SYSTEM").particle_system
pt_.vertex_group_density = "densite"; pt_.vertex_group_length = "densite"
pt = pt_.settings
pt.type = "HAIR"; pt.count = 9000; pt.hair_length = 0.012; pt.material = 2; pt.use_modifier_stack = True
pt.child_type = "INTERPOLATED"; pt.rendered_child_count = 40; pt.child_percent = 8
pt.root_radius = 0.0008; pt.tip_radius = 0.0; pt.radius_scale = 0.2; pt.length_random = 0.25
pt.roughness_1 = 0.002; pt.clump_factor = 0.1; pt.render_step = 4; pt.hair_step = 4

iris = bpy.data.materials.new("Iris"); iris.use_nodes = True
b = iris.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin("a8741c"), 1)
b.inputs["Roughness"].default_value = 0.0; b.inputs["Coat Weight"].default_value = 1.0
pup = mat("Pupille", (0.004, 0.003, 0.002), 0.05)
nez = mat("Nez", lin("b5655f"), 0.45)
blanc = mat("Reflet", (1, 1, 1), 0.0)
REG = d_(0, 1, 0.05)
yeux = []
for s, o in zip((-1, 1), OEIL):
    surf = tete_pt(o); centre = surf - o * 0.009
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.023, location=centre, segments=48, ring_count=24)
    oe = bpy.context.object; oe.data.materials.append(iris); bpy.ops.object.shade_smooth()
    regard = (o * 0.35 + REG * 0.65).normalized()
    rot = regard.to_track_quat("Y", "Z").to_euler()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.014, location=centre + regard * 0.0213, rotation=rot, segments=32, ring_count=16)
    pp = bpy.context.object; pp.scale = (0.72, 0.28, 1.0); pp.data.materials.append(pup); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.004, location=centre + regard * 0.023 + Vector((-0.007, 0, 0.008)))
    bpy.context.object.data.materials.append(blanc)
    yeux.append(centre)
    # oreille : cornet poilu + intérieur rose, base enfoncée dans le crâne
    do = d_(s * 0.55, 0.08, 0.83); base = tete_pt(do) - do * 0.012
    rot_o = (math.radians(-8), math.radians(s * 20), 0)
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.042, depth=0.07, location=base + Vector((0, 0, 0.03)), rotation=rot_o)
    ore = bpy.context.object; ore.scale = (1.0, 0.42, 1.0); bpy.ops.object.shade_smooth()
    ore.data.materials.append(peau); ore.data.materials.append(fur)
    po = ore.modifiers.new("Poils", "PARTICLE_SYSTEM").particle_system.settings
    po.type = "HAIR"; po.count = 1500; po.hair_length = 0.006; po.material = 2
    po.child_type = "INTERPOLATED"; po.rendered_child_count = 20; po.root_radius = 0.0006; po.tip_radius = 0; po.radius_scale = 0.2
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.028, depth=0.048, location=base + Vector((0, 0.006, 0.022)), rotation=rot_o)
    inr = bpy.context.object; inr.scale = (1.0, 0.25, 1.0); bpy.ops.object.shade_smooth()
    inr.data.materials.append(mat("OreilleIn", lin("d6a094"), 0.85, sheen=0.8))
np_ = tete_pt(NEZ)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0072, location=np_ + NEZ * 0.001); nz = bpy.context.object
nz.scale = (1.35, 0.6, 0.75); nz.data.materials.append(nez); bpy.ops.object.shade_smooth()
face = (yeux[0] + yeux[1]) / 2
moust = mat("Moustache", (0.85, 0.82, 0.78), 0.3)
for s in (-1, 1):
    racine = tete_pt(d_(s * 0.22, 0.9, -0.42))
    for k in range(4):
        cu = bpy.data.curves.new(f"Moust{s}{k}", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.00035
        sp = cu.splines.new("POLY"); sp.points.add(2)
        a = math.radians(-8 + k * 9)
        for j, t in enumerate((0, 0.5, 1)):
            x = s * (0.004 + 0.075 * t); z = 0.075 * t * math.sin(a) - 0.012 * t * t
            sp.points[j].co = (racine.x + x, racine.y - 0.02 * t, racine.z + z, 1)
        sp.points[0].radius = 1.0; sp.points[2].radius = 0.2
        ob = bpy.data.objects.new(f"Moust{s}{k}", cu); sc.collection.objects.link(ob); cu.materials.append(moust)

# ---------- salon sobre pour le test ----------
def boite(nom, loc, t, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); x = bpy.context.object; x.scale = [v / 2 for v in t]; x.data.materials.append(m); return x
boite("Sol", (0, 0, -0.01), (8, 8, 0.02), mat("Parquet", lin("c4935f"), 0.45))
boite("Mur", (0, -1.4, 1.5), (8, 0.04, 3), mat("Mur", lin("f3e7d6"), 0.95))
boite("Soubassement", (0, -1.37, 0.45), (8, 0.02, 0.9), mat("Terra", lin("cf7f58"), 0.9))
bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=1.0, location=(-0.45, -0.6, 0.5)); x = bpy.context.object; x.data.materials.append(mat("Sisal", lin("c9ab7a"), 0.9))

bpy.ops.object.light_add(type="SUN", rotation=(math.radians(55), 0, math.radians(-120))); s_ = bpy.context.object.data; s_.energy = 3.0; s_.color = (1.0, 0.8, 0.58); s_.angle = math.radians(6)
bpy.ops.object.light_add(type="AREA", location=(1.0, 1.4, 1.0), rotation=(math.radians(60), 0, math.radians(140))); a_ = bpy.context.object.data; a_.energy = 50; a_.size = 1.5

bpy.ops.object.camera_add(location=(0.22, 0.95, 0.52)); cam = bpy.context.object; sc.camera = cam
cible = Vector((0.0, 0.02, 0.27)); cam.rotation_euler = (cible - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 60; cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (face - cam.location).length; cam.data.dof.aperture_fstop = 2.8

sc.render.filepath = SORTIE
bpy.ops.render.render(write_still=True)
print("RENDU_OK", SORTIE, flush=True)
