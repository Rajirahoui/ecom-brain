"""Chaton peluche tigré, riggé, avec des poses posées par clés.

construire_chat(sc, origine) construit le chat assis, face à +Y, sur le point `origine`.
Les poses (assis, tete_vers, oreilles, griffer, saut, couche, cligner, queue) posent des clés
sur une image ou un intervalle d'images.

Le corps est un squelette de sommets habillé par le modificateur Skin. Blender en tire une
armature (un os par arête), placée AVANT le Skin dans la pile : les os déplacent les sommets
du squelette, puis la peau se reconstruit dessus. Chaque sommet pèse 1 sur le seul os dont il
est la pointe. La tête, les yeux et les oreilles sont des objets à part, parentés à l'os du cou.
Le clignement écrase l'oeil en hauteur (pas de paupière : une coque nue se lisait comme un bouton).
"""
import bpy, bmesh, math
from mathutils import Vector, Quaternion, Matrix
from commun import lin, mat

# ---------- squelette du chat assis (vue de face = +Y) : position, rayon de peau x, rayon y ----------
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
QUEUE = [(math.sin(k * 0.9) * 0.15 + 0.02, -0.14 - math.cos(k * 0.9) * 0.02 + k * 0.035, 0.02 + 0.004 * k) for k in range(1, 7)]   # finit sur le côté, pas devant les pattes
ARETES = [("bassin", "dos"), ("dos", "torse"), ("torse", "cou"),
          ("torse", "epauleG"), ("torse", "epauleD"), ("epauleG", "coudeG"), ("epauleD", "coudeD"),
          ("coudeG", "piedAvG"), ("coudeD", "piedAvD"), ("bassin", "cuisseG"), ("bassin", "cuisseD"),
          ("cuisseG", "piedArG"), ("cuisseD", "piedArD")]
NOEUDS = list(P.keys()) + [f"q{i}" for i in range(len(QUEUE))]

# ---------- tête : sphère déformée par des bosses (museau, joues) et des creux (orbites) ----------
C = Vector((0, 0.075, 0.33)); RAY = Vector((0.1, 0.09, 0.085))
def d_(x, y, z): return Vector((x, y, z)).normalized()
OEIL = [d_(s * 0.36, 0.88, 0.12) for s in (-1, 1)]
NEZ = d_(0, 0.93, -0.22)
BOSSES = [(d_(0, 0.9, -0.45), 0.03, 0.28), (d_(-0.2, 0.9, -0.42), 0.012, 0.15), (d_(0.2, 0.9, -0.42), 0.012, 0.15),
          (d_(-0.6, 0.6, -0.5), 0.014, 0.42), (d_(0.6, 0.6, -0.5), 0.014, 0.42), (d_(0, 0.35, 0.94), -0.006, 0.5)]
BOSSES += [(o, -0.011, 0.17) for o in OEIL]


def tete_pt(d):
    r = Vector((d.x * RAY.x, d.y * RAY.y, d.z * RAY.z))
    bosse = sum(amp * math.exp(-(d.angle(c) ** 2) / (2 * sg * sg)) for c, amp, sg in BOSSES)
    return C + r + d * bosse


def _fourrure():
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
    return fur


def _poils(obj, nombre, longueur, enfants=40, rayon=0.0009, pile=True, groupe=None):
    ps_ = obj.modifiers.new("Poils", "PARTICLE_SYSTEM").particle_system
    if groupe:
        ps_.vertex_group_density = groupe; ps_.vertex_group_length = groupe
    ps = ps_.settings
    ps.type = "HAIR"; ps.count = nombre; ps.hair_length = longueur; ps.material = 2; ps.use_modifier_stack = pile
    ps.child_type = "INTERPOLATED"; ps.rendered_child_count = enfants; ps.child_percent = 8
    ps.root_radius = rayon; ps.tip_radius = 0.0; ps.radius_scale = 0.2
    ps.roughness_1 = 0.003; ps.roughness_endpoint = 0.002; ps.clump_factor = 0.1
    ps.render_step = 4; ps.hair_step = 4; ps.length_random = 0.3


def _corps(sc):
    me = bpy.data.meshes.new("ChatSkin"); obj = bpy.data.objects.new("Chat", me); sc.collection.objects.link(obj)
    bm = bmesh.new(); idx = {k: bm.verts.new(co) for k, (co, _, _) in P.items()}
    prev = idx["bassin"]
    for co in QUEUE:
        v = bm.verts.new(co); bm.edges.new((prev, v)); prev = v
    for a, b in ARETES:
        bm.edges.new((idx[a], idx[b]))
    bm.to_mesh(me); bm.free()
    sk = obj.modifiers.new("Skin", "SKIN"); sk.use_smooth_shade = True
    sub = obj.modifiers.new("Lisse", "SUBSURF"); sub.levels = 2; sub.render_levels = 3
    noms = list(P.keys())
    for i, sv in enumerate(me.skin_vertices[0].data):
        if i < len(noms):
            _, rx, ry = P[noms[i]]; sv.radius = (rx, ry)
        else:
            t = (i - len(noms)) / len(QUEUE); r = 0.022 * (1 - 0.5 * t); sv.radius = (r, r)
    me.skin_vertices[0].data[noms.index("bassin")].use_root = True
    return obj


def _armature(sc, obj):
    avant = set(bpy.data.objects)
    for o in sc.objects: o.select_set(False)
    bpy.context.view_layer.objects.active = obj; obj.select_set(True)
    bpy.ops.object.skin_armature_create(modifier="Skin")
    arm = next(o for o in bpy.data.objects if o not in avant and o.type == "ARMATURE"); arm.name = "ChatOs"
    obj.modifiers.move(list(obj.modifiers).index(obj.modifiers["Armature"]), 0)
    if obj.modifiers[0].type != "ARMATURE":
        raise RuntimeError("l'Armature doit précéder le Skin")
    coords = [Vector(P[k][0]) for k in P] + [Vector(q) for q in QUEUE]
    os_de = {}
    for b in arm.data.bones:
        t = arm.matrix_world @ Vector(b.tail_local)
        k = min(range(len(coords)), key=lambda i: (coords[i] - t).length)
        os_de[NOEUDS[k]] = b.name
    for g in list(obj.vertex_groups):
        obj.vertex_groups.remove(g)
    for noeud, nom_os in os_de.items():
        obj.vertex_groups.new(name=nom_os).add([NOEUDS.index(noeud)], 1.0, "REPLACE")
    return arm, os_de


def _tete(peau, fur):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=96, ring_count=48, location=(0, 0, 0))
    tete = bpy.context.object; tete.name = "Tete"
    vg = tete.vertex_groups.new(name="densite")
    for v in tete.data.vertices:
        d = v.co.normalized(); v.co = tete_pt(d)
        w = 1.0
        for o in OEIL: w *= 1 - math.exp(-(d.angle(o) ** 2) / (2 * 0.11 ** 2))
        w *= 1 - math.exp(-(d.angle(NEZ) ** 2) / (2 * 0.06 ** 2))
        vg.add([v.index], max(0.0, w), "REPLACE")
    bpy.ops.object.shade_smooth()
    mt = tete.modifiers.new("Lisse", "SUBSURF"); mt.levels = 1; mt.render_levels = 1
    tete.data.materials.append(peau); tete.data.materials.append(fur)
    _poils(tete, 9000, 0.012, rayon=0.0008, groupe="densite")
    return tete


def _yeux_oreilles(peau, fur):
    """Rend (pièces rigides de la tête, iris, oreilles)."""
    iris = bpy.data.materials.new("Iris"); iris.use_nodes = True
    b = iris.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin("a8741c"), 1)
    b.inputs["Roughness"].default_value = 0.0; b.inputs["Coat Weight"].default_value = 1.0
    pup = mat("Pupille", (0.004, 0.003, 0.002), 0.05)
    blanc = mat("Reflet", (1, 1, 1), 0.0)
    regard_0 = d_(0, 1, 0.05)
    pieces, irises, oreilles = [], [], []
    for s, o in zip((-1, 1), OEIL):
        centre = tete_pt(o) - o * 0.009
        regard = (o * 0.35 + regard_0 * 0.65).normalized()
        rot = regard.to_track_quat("Y", "Z").to_euler()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.023, location=centre, segments=48, ring_count=24)
        oe = bpy.context.object; oe.data.materials.append(iris); bpy.ops.object.shade_smooth(); irises.append(oe)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.014, location=centre + regard * 0.0213, rotation=rot, segments=32, ring_count=16)
        pp = bpy.context.object; pp.scale = (0.72, 0.28, 1.0); pp.data.materials.append(pup); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.004, location=centre + regard * 0.023 + Vector((-0.007, 0, 0.008)))
        rf = bpy.context.object; rf.data.materials.append(blanc)
        bpy.context.view_layer.update()
        for x in (pp, rf):          # pupille et reflet suivent l'iris : le clignement les écrase avec lui
            x.parent = oe; x.matrix_parent_inverse = oe.matrix_world.inverted()
        pieces.append(oe)
        # oreille : cornet poilu, pivot à sa base, intérieur rose enfant de l'oreille
        do = d_(s * 0.55, 0.08, 0.83); base = tete_pt(do) - do * 0.012
        rot_o = (math.radians(-8), math.radians(s * 20), 0)
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.042, depth=0.07, location=(0, 0, 0))
        ore = bpy.context.object; ore.name = f"Oreille{s}"; ore.data.transform(Matrix.Translation((0, 0, 0.035)))
        ore.data.transform(Matrix.Diagonal((1.0, 0.42, 1.0, 1.0)))
        ore.location = base - Vector((0, 0, 0.005)); ore.rotation_euler = rot_o; bpy.ops.object.shade_smooth()
        ore.data.materials.append(peau); ore.data.materials.append(fur)
        _poils(ore, 1500, 0.006, enfants=20, rayon=0.0006, pile=False)
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.025, depth=0.046, location=(0, 0, 0))
        inr = bpy.context.object; inr.data.transform(Matrix.Translation((0, 0, 0.024)))
        inr.data.transform(Matrix.Diagonal((1.0, 0.25, 1.0, 1.0))); bpy.ops.object.shade_smooth()
        inr.data.materials.append(mat("OreilleIn", lin("b9786f"), 0.9, sheen=0.3))
        inr.parent = ore; inr.location = (0, 0.0105, 0.004)   # devant la face avant du cornet (0,042 × 0,42)
        oreilles.append(ore); pieces.append(ore)
    nez = mat("Nez", lin("b5655f"), 0.45)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0072, location=tete_pt(NEZ) + NEZ * 0.001); nz = bpy.context.object
    nz.scale = (1.35, 0.6, 0.75); nz.data.materials.append(nez); bpy.ops.object.shade_smooth(); pieces.append(nz)
    moust = mat("Moustache", (0.85, 0.82, 0.78), 0.3)
    for s in (-1, 1):
        r0 = tete_pt(d_(s * 0.22, 0.9, -0.42))
        for k in range(4):
            cu = bpy.data.curves.new(f"Moust{s}{k}", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.00035
            sp = cu.splines.new("POLY"); sp.points.add(2)
            a = math.radians(-8 + k * 9)
            for j, t in enumerate((0, 0.5, 1)):
                x = s * (0.004 + 0.075 * t); z = 0.075 * t * math.sin(a) - 0.012 * t * t
                sp.points[j].co = (r0.x + x, r0.y - 0.02 * t, r0.z + z, 1)
            sp.points[0].radius = 1.0; sp.points[2].radius = 0.2
            ob = bpy.data.objects.new(f"Moust{s}{k}", cu); bpy.context.collection.objects.link(ob); cu.materials.append(moust)
            pieces.append(ob)
    return pieces, irises, oreilles


def _au_os(objet, arm, nom_os):
    mw = objet.matrix_world.copy()
    objet.parent = arm; objet.parent_type = "BONE"; objet.parent_bone = nom_os
    bpy.context.view_layer.update(); objet.matrix_world = mw


def construire_chat(sc, origine=Vector((0, 0, 0))):
    racine = bpy.data.objects.new("ChatRacine", None); sc.collection.objects.link(racine)
    corps = _corps(sc)
    arm, os_de = _armature(sc, corps)
    peau = mat("Peau", lin("5d3e28"), 0.8); fur = _fourrure()
    corps.data.materials.append(peau); corps.data.materials.append(fur)
    _poils(corps, 14000, 0.016)
    tete = _tete(peau, fur)
    pieces, irises, oreilles = _yeux_oreilles(peau, fur)
    bpy.context.view_layer.update()
    for o in [tete] + pieces:
        _au_os(o, arm, os_de["cou"])
    corps.parent = racine; arm.parent = racine
    cibles = []
    for s, pied in ((-1, "piedAvG"), (1, "piedAvD")):
        e = bpy.data.objects.new(f"Cible{s}", None); sc.collection.objects.link(e); e.parent = racine
        e.location = P[pied][0]; cibles.append(e)
        c = arm.pose.bones[os_de[pied]].constraints.new("IK"); c.target = e; c.chain_count = 2; c.influence = 0.0
    racine.location = origine
    bpy.context.view_layer.update()
    return {"racine": racine, "armature": arm, "corps": corps, "tete": tete, "yeux": irises,
            "oreilles": oreilles, "cibles": cibles, "os": os_de}


# ---------- poses ----------
def _pb(ch, noeud):
    return ch["armature"].pose.bones[ch["os"][noeud]]


def _tourner(ch, noeud, f, *rotations):
    """Tourne l'os qui finit sur `noeud`, angles en degrés autour d'axes du monde au repos."""
    pb = _pb(ch, noeud); M = pb.bone.matrix_local.to_quaternion(); q = Quaternion()
    for axe, a in rotations:
        q = Quaternion(Vector(axe), math.radians(a)) @ q
    pb.rotation_mode = "QUATERNION"; pb.rotation_quaternion = M.inverted() @ q @ M
    pb.keyframe_insert("rotation_quaternion", frame=f)


def _repos(ch, f):
    for pb in ch["armature"].pose.bones:
        pb.rotation_mode = "QUATERNION"; pb.rotation_quaternion = Quaternion(); pb.keyframe_insert("rotation_quaternion", frame=f)
    for pied in ("piedAvG", "piedAvD"):
        c = _pb(ch, pied).constraints["IK"]; c.influence = 0.0; c.keyframe_insert("influence", frame=f)


def _z_min(ch):
    dg = bpy.context.evaluated_depsgraph_get(); ev = ch["corps"].evaluated_get(dg); m = ev.to_mesh()
    z = min((ch["corps"].matrix_world @ v.co).z for v in m.vertices); ev.to_mesh_clear(); return z


def _au_sol(ch, f):
    """Décale tout le squelette (os racine) pour que le point le plus bas touche le support."""
    sc = bpy.context.scene; racine = _pb(ch, "bassin")
    racine.location = (0, 0, 0); racine.keyframe_insert("location", frame=f); sc.frame_set(f)
    ecart = ch["racine"].matrix_world.translation.z + 0.002 - _z_min(ch)
    M = racine.bone.matrix_local.to_quaternion()
    racine.location = M.inverted() @ Vector((0, 0, ecart)); racine.keyframe_insert("location", frame=f)


def assis(ch, f):
    _repos(ch, f); _au_sol(ch, f)


def couche(ch, f):
    """En pain : le dos bascule vers l'avant, les pattes avant se replient sous la poitrine, la tête reste droite."""
    _repos(ch, f)
    _tourner(ch, "dos", f, ((1, 0, 0), -70))
    _tourner(ch, "cou", f, ((1, 0, 0), 62))
    for c in ("coudeG", "coudeD"): _tourner(ch, c, f, ((1, 0, 0), 70))      # bras de nouveau vertical
    for p in ("piedAvG", "piedAvD"): _tourner(ch, p, f, ((1, 0, 0), -90))  # avant-bras replié vers l'arrière
    _au_sol(ch, f)


def tete_vers(ch, f, lacet_deg, tangage_deg):
    """Lacet positif : vers la gauche de l'image. Tangage positif : lever la tête."""
    _tourner(ch, "cou", f, ((0, 0, 1), lacet_deg), ((1, 0, 0), tangage_deg))


def oreilles(ch, f, basses):
    for s, o in zip((-1, 1), ch["oreilles"]):
        o.delta_rotation_euler = (math.radians(20), math.radians(s * 30), 0) if basses else (0, 0, 0)
        o.keyframe_insert("delta_rotation_euler", frame=f)


def cligner(ch, f, lent=False):
    """Clignement façon film d'animation : l'oeil s'écrase en hauteur puis se rouvre. `lent` : clignement de confiance."""
    pas = ((0, 1), (3, 0.45), (5, 0.06), (11, 0.06), (14, 0.45), (17, 1)) if lent else ((0, 1), (2, 0.45), (3, 0.06), (5, 0.45), (7, 1))
    for oe in ch["yeux"]:
        for df, h in pas:
            oe.delta_scale = (1, 1, h); oe.keyframe_insert("delta_scale", frame=f + df)


def griffer(ch, f0, f1, cible, course=0.08):
    """Les deux pattes avant tirent tour à tour vers `cible` (point du monde), un aller tous les 8 images.
    `course` : hauteur parcourue par la patte à chaque coup de griffe."""
    for pied in ("piedAvG", "piedAvD"):
        c = _pb(ch, pied).constraints["IK"]
        for f, v in ((f0 - 3, 0.0), (f0, 1.0), (f1, 1.0), (f1 + 3, 0.0)):
            c.influence = v; c.keyframe_insert("influence", frame=f)
    inv = ch["racine"].matrix_world.inverted()
    for k, e in enumerate(ch["cibles"]):
        s = -1 if k == 0 else 1
        for f in range(f0, f1 + 1, 4):
            haut = ((f - f0) // 4 + k) % 2 == 0
            e.location = inv @ (Vector(cible) + Vector((s * 0.03, 0, course * 0.6 if haut else -course * 0.4)))
            e.keyframe_insert("location", frame=f)


def saut(ch, f0, f1, depart, arrivee):
    """Bond en arc de `depart` à `arrivee` (points du monde) : appel accroupi, étirement en l'air, réception."""
    r = ch["racine"]; depart, arrivee = Vector(depart), Vector(arrivee)
    sommet = max(depart.z, arrivee.z) + 0.25
    for f in range(f0, f1 + 1):
        t = (f - f0) / max(1, f1 - f0)
        p = depart.lerp(arrivee, t); p.z = (1 - t) ** 2 * depart.z + 2 * t * (1 - t) * sommet + t * t * arrivee.z
        r.location = p; r.keyframe_insert("location", frame=f)
    mi = (f0 + f1) // 2
    _repos(ch, f0); _tourner(ch, "dos", f0, ((1, 0, 0), -15))
    _repos(ch, mi)
    for n in ("coudeG", "coudeD"): _tourner(ch, n, mi, ((1, 0, 0), 60))
    for n in ("piedArG", "piedArD"): _tourner(ch, n, mi, ((1, 0, 0), -60))
    _repos(ch, f1)


def queue(ch, f0, f1, amp_deg=18):
    for f in range(f0, f1 + 1, 3):
        for i in range(len(QUEUE)):
            _tourner(ch, f"q{i}", f, ((0, 0, 1), amp_deg * math.sin(2 * math.pi * f / 45 + i * 0.6)))
