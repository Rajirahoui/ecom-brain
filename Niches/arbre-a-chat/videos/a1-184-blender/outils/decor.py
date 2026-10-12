"""Décor du film : salon haussmannien chaud, canapé bouclé griffé, arbre à chat A1 184 cm.

Repère : sol en z = 0, mur du fond vers -Y, caméra côté +Y.
Les hauteurs de l'A1 sont relevées sur `build-theme/maquette-a1/a1-packshot.jpg`
(1 px ≈ 3 mm, arbre de 184 cm), configuration et proportions gardées.
"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from commun import lin, mat

BEIGE = "d9c6a5"; SISAL = "cdb58a"; CREME = "efe6d8"; CHENE = "c8a27a"; MUR = "e9dccb"

# niveaux où le chat peut se poser (m) : marchepied, toit de la niche basse, hamac, marche gauche,
# grand plateau, toit de la niche haute, perchoir droit, perchoir haut
NIVEAUX = [0.18, 0.36, 0.54, 0.75, 0.99, 1.33, 1.45, 1.84]


# ---------- matériaux ----------
def peluche(nom="Peluche", couleur=BEIGE):
    m = mat(nom, lin(couleur), 0.95, sheen=1.0)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    bruit = nt.nodes.new("ShaderNodeTexNoise"); bruit.inputs["Scale"].default_value = 420; bruit.inputs["Detail"].default_value = 4
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.35; bump.inputs["Distance"].default_value = 0.002
    nt.links.new(bruit.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def sisal():
    m = mat("Sisal", lin(SISAL), 0.9)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; L = nt.links
    tc = nt.nodes.new("ShaderNodeTexCoord")
    onde = nt.nodes.new("ShaderNodeTexWave"); onde.wave_type = "BANDS"; onde.bands_direction = "Z"
    onde.inputs["Scale"].default_value = 70; onde.inputs["Distortion"].default_value = 1.5; onde.inputs["Detail"].default_value = 6
    fib = nt.nodes.new("ShaderNodeTexNoise"); fib.inputs["Scale"].default_value = 900
    mx = nt.nodes.new("ShaderNodeMath")
    rampe = nt.nodes.new("ShaderNodeValToRGB"); e = rampe.color_ramp.elements
    e[0].color = (*lin("b39668"), 1); e[1].color = (*lin("e6d4ab"), 1)
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.8; bump.inputs["Distance"].default_value = 0.004
    mx.operation = "MULTIPLY_ADD"; mx.inputs[2].default_value = 0.55
    L.new(tc.outputs["Object"], onde.inputs["Vector"]); L.new(onde.outputs["Fac"], mx.inputs[0]); L.new(fib.outputs["Fac"], mx.inputs[1])
    L.new(mx.outputs[0], rampe.inputs["Fac"]); L.new(rampe.outputs["Color"], b.inputs["Base Color"])
    L.new(onde.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def boucle():
    """Tissu bouclé crème : grosses bouclettes en relief, voile de reflet doux."""
    m = mat("Boucle", lin(CREME), 0.9, sheen=0.8)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; L = nt.links
    vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 260
    br = nt.nodes.new("ShaderNodeTexNoise"); br.inputs["Scale"].default_value = 60
    ad = nt.nodes.new("ShaderNodeMath"); ad.operation = "ADD"
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.9; bump.inputs["Distance"].default_value = 0.004
    L.new(vor.outputs["Distance"], ad.inputs[0]); L.new(br.outputs["Fac"], ad.inputs[1])
    L.new(ad.outputs[0], bump.inputs["Height"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


# ---------- formes ----------
def _lier(o, coll):
    for c in o.users_collection: c.objects.unlink(o)
    coll.objects.link(o); return o


def boite(nom, centre, taille, m, biseau=0.0, coll=None):
    bpy.ops.mesh.primitive_cube_add(location=centre); o = bpy.context.object; o.name = nom
    o.scale = [v / 2 for v in taille]
    if biseau:
        bv = o.modifiers.new("Biseau", "BEVEL"); bv.width = biseau; bv.segments = 4; bv.limit_method = "NONE"
        bv.use_clamp_overlap = True
        o.modifiers.new("Echelle", "WEIGHTED_NORMAL")
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o if coll is None else _lier(o, coll)


def poils_courts(o, densite, longueur=0.004, couleur_slot=2):
    aire = sum(p.area for p in o.data.polygons) * max(o.scale) ** 2
    ps_ = o.modifiers.new("Peluche", "PARTICLE_SYSTEM").particle_system; ps = ps_.settings
    ps.type = "HAIR"; ps.count = max(200, int(aire * densite)); ps.hair_length = longueur; ps.material = couleur_slot
    ps.use_modifier_stack = True; ps.child_type = "INTERPOLATED"; ps.rendered_child_count = 12
    ps.root_radius = 0.0007; ps.tip_radius = 0.0; ps.radius_scale = 0.2; ps.length_random = 0.4
    ps.roughness_2 = 0.002; ps.hair_step = 3; ps.render_step = 3


def poil_peluche():
    m = bpy.data.materials.new("PoilPeluche"); m.use_nodes = True; n = m.node_tree.nodes
    n.clear(); hb = n.new("ShaderNodeBsdfHairPrincipled"); hb.parametrization = "COLOR"
    hb.inputs["Color"].default_value = (*lin(BEIGE), 1); hb.inputs["Roughness"].default_value = 0.5
    out = n.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(hb.outputs[0], out.inputs["Surface"])
    return m


def poteau(nom, x, y, z0, z1, m, coll):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=z1 - z0, location=(x, y, (z0 + z1) / 2), vertices=48)
    o = bpy.context.object; o.name = nom; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return _lier(o, coll)


def niche(nom, centre, taille, mp, coll, cote=1):
    """Cube creux en peluche, arche devant et arche sur le côté (`cote` = -1 gauche, 1 droite)."""
    o = boite(nom, centre, taille, mp, biseau=0.02, coll=coll)
    vide = boite(nom + "Vide", centre + Vector((0, 0, 0.015)), [taille[0] - 0.04, taille[1] - 0.04, taille[2] - 0.03], mp, coll=coll)
    arches = []
    for axe in ("Y", "X"):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.075, depth=0.2, vertices=48)
        c = bpy.context.object; _lier(c, coll)
        bpy.ops.mesh.primitive_cube_add(); q = bpy.context.object; _lier(q, coll); q.scale = (0.075, 0.1, 0.06)
        if axe == "Y":
            c.rotation_euler = (math.radians(90), 0, 0); c.location = centre + Vector((0, taille[1] / 2, -0.01))
            q.location = centre + Vector((0, taille[1] / 2, -taille[2] / 2 + 0.03))
        else:
            c.rotation_euler = (0, math.radians(90), 0); c.location = centre + Vector((cote * taille[0] / 2, 0, -0.01))
            q.location = centre + Vector((cote * taille[0] / 2, 0, -taille[2] / 2 + 0.03)); q.scale = (0.1, 0.075, 0.06)
        arches += [c, q]
    for t in [vide] + arches:
        bo = o.modifiers.new("Creux", "BOOLEAN"); bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; bo.object = t
        t.hide_render = True; t.hide_viewport = True
    o.modifiers.move(0, len(o.modifiers) - 1)   # biseau après les trous
    return o


def cuvette(nom, centre, rx, ry, mp, coll):
    """Perchoir : fond rembourré et bourrelet tout autour, sommet du bourrelet en centre.z."""
    fond = boite(nom, centre - Vector((0, 0, 0.045)), [2 * rx, 2 * ry, 0.04], mp, biseau=0.018, coll=coll)
    # le tore est construit à la largeur, puis seulement tassé en profondeur : le boudin reste rond
    bpy.ops.mesh.primitive_torus_add(major_radius=rx - 0.035, minor_radius=0.042, major_segments=64, minor_segments=16,
                                     location=centre - Vector((0, 0, 0.042)))   # haut du bourrelet = centre.z
    t = bpy.context.object; t.name = nom + "Bord"; _lier(t, coll)
    t.data.transform(Matrix.Diagonal((1, (ry - 0.035) / (rx - 0.035), 1, 1)))
    t.data.materials.append(mp)
    for p in t.data.polygons: p.use_smooth = True
    return fond, t


def pompon(nom, accroche, mp, coll, longueur=0.11):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0015, depth=longueur, location=accroche - Vector((0, 0, longueur / 2)))
    fil = bpy.context.object; fil.name = nom + "Fil"; _lier(fil, coll); fil.data.materials.append(mat("Fil", lin("e8dcc4"), 0.8))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.024, location=accroche - Vector((0, 0, longueur + 0.02)))
    b = bpy.context.object; b.name = nom; _lier(b, coll); b.data.materials.append(mp)
    for p in b.data.polygons: p.use_smooth = True
    pivot = bpy.data.objects.new(nom + "Pivot", None); coll.objects.link(pivot); pivot.location = accroche
    for x in (fil, b):
        x.parent = pivot; x.matrix_parent_inverse = Matrix.Translation(-accroche)
    return pivot


# ---------- l'arbre A1 ----------
def construire_a1(sc, origine):
    coll = bpy.data.collections.new("A1"); sc.collection.children.link(coll)
    mp = peluche(); ms = sisal(); poil = poil_peluche()
    O = Vector(origine)
    plats = []
    def plat(nom, c, t):
        o = boite(nom, O + Vector(c), t, mp, biseau=0.012, coll=coll); o.data.materials.append(poil); plats.append(o); return o

    plat("Base", (0, 0, 0.02), (0.55, 0.45, 0.04))
    plat("Marchepied", (-0.12, 0.12, 0.165), (0.26, 0.2, 0.03))
    basse = niche("NicheBasse", O + Vector((0.12, -0.02, 0.2)), (0.3, 0.3, 0.32), mp, coll, cote=1); basse.data.materials.append(poil); plats.append(basse)
    # hamac : cadre en anneau + toile creusée
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.018, major_segments=64, minor_segments=12, location=O + Vector((-0.02, 0.06, 0.54)))
    cadre = bpy.context.object; cadre.name = "HamacCadre"; _lier(cadre, coll); cadre.data.transform(Matrix.Diagonal((0.18, 0.15, 1, 1)))
    cadre.data.materials.append(mp); [setattr(p, "use_smooth", True) for p in cadre.data.polygons]
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.001], context="VERTS")
    me = bpy.data.meshes.new("Hamac"); bm.to_mesh(me); bm.free()
    toile = bpy.data.objects.new("Hamac", me); coll.objects.link(toile)
    toile.location = O + Vector((-0.02, 0.06, 0.54)); toile.scale = (0.175, 0.145, 0.07)
    me.materials.append(mp); me.materials.append(poil); [setattr(p, "use_smooth", True) for p in me.polygons]
    so = toile.modifiers.new("Epaisseur", "SOLIDIFY"); so.thickness = 0.1
    plats.append(toile)
    plat("MarcheGauche", (-0.2, 0.06, 0.735), (0.26, 0.16, 0.03))
    plat("Plateau", (0, 0, 0.975), (0.5, 0.42, 0.03))
    haute = niche("NicheHaute", O + Vector((-0.04, -0.03, 1.15)), (0.32, 0.3, 0.32), mp, coll, cote=-1); haute.data.materials.append(poil); plats.append(haute)
    plat("ToitNiche", (-0.04, -0.03, 1.32), (0.33, 0.31, 0.02))
    fd, bd = cuvette("PerchoirDroit", O + Vector((0.22, 0.02, 1.45)), 0.17, 0.15, mp, coll); fd.data.materials.append(poil); plats += [fd]
    fh, bh = cuvette("PerchoirHaut", O + Vector((-0.05, -0.02, 1.84)), 0.19, 0.16, mp, coll); fh.data.materials.append(poil); plats += [fh]
    for o in plats:
        poils_courts(o, 9000)
    poteaux = [
        poteau("Poteau1", O.x - 0.12, O.y + 0.12, 0.04, 0.15, ms, coll),
        poteau("Poteau2", O.x + 0.07, O.y + 0.14, 0.04, 0.66, ms, coll),
        poteau("Poteau3", O.x - 0.17, O.y - 0.1, 0.04, 0.96, ms, coll),
        poteau("Poteau4", O.x + 0.2, O.y - 0.08, 0.36, 0.96, ms, coll),
        poteau("Poteau5", O.x + 0.22, O.y + 0.02, 0.99, 1.4, ms, coll),
        poteau("Poteau6", O.x - 0.05, O.y - 0.02, 1.33, 1.79, ms, coll),
        poteau("Poteau7", O.x - 0.2, O.y + 0.1, 0.18, 0.72, ms, coll),
    ]
    plat("Chapeau", (0.07, 0.14, 0.675), (0.13, 0.13, 0.025))
    pompons = [pompon("Pompon1", O + Vector((0.1, 0.1, 1.755)), mp, coll),
               pompon("Pompon2", O + Vector((0.3, 0.1, 1.365)), mp, coll),
               pompon("Pompon3", O + Vector((0.0, 0.16, 0.96)), mp, coll),
               pompon("Pompon4", O + Vector((-0.24, 0.1, 0.72)), mp, coll, longueur=0.08)]
    return {"collection": coll, "niveaux": list(NIVEAUX), "poteaux": poteaux, "pompons": pompons,
            "sommet": O + Vector((-0.05, -0.02, 1.80)), "poteau_griffe": O + Vector((0.07, 0.14 + 0.045, 0.35))}


# ---------- le canapé bouclé, accoudoir gauche griffé ----------
def construire_canape(sc, origine):
    coll = bpy.data.collections.new("Canape"); sc.collection.children.link(coll)
    O = Vector(origine); mb = boucle()
    boite("Socle", O + Vector((0, 0.0, 0.2)), (1.8, 0.9, 0.26), mb, biseau=0.1, coll=coll)
    boite("DosStructure", O + Vector((0, -0.37, 0.52)), (1.8, 0.18, 0.6), mb, biseau=0.09, coll=coll)
    for x in (-0.4, 0.4):
        boite("Coussin", O + Vector((x, 0.05, 0.4)), (0.78, 0.72, 0.16), mb, biseau=0.075, coll=coll)
        d = boite("CoussinDos", O + Vector((x, -0.25, 0.66)), (0.78, 0.2, 0.4), mb, biseau=0.095, coll=coll)
        d.rotation_euler = (math.radians(-10), 0, 0)
    acc = {}
    for s in (-1, 1):
        boite(f"AccoudoirBas{s}", O + Vector((s * 0.86, 0, 0.24)), (0.24, 0.88, 0.4), mb, biseau=0.1, coll=coll)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.15, depth=0.88, vertices=64, location=O + Vector((s * 0.86, 0, 0.5)), rotation=(math.radians(90), 0, 0))
        a = bpy.context.object; a.name = f"Accoudoir{s}"; _lier(a, coll); a.data.materials.append(mb)
        bv = a.modifiers.new("Biseau", "BEVEL"); bv.width = 0.07; bv.segments = 6
        for p in a.data.polygons: p.use_smooth = True
        acc[s] = a
    for x in (-0.8, 0.8):
        for y in (-0.38, 0.38):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.022, depth=0.07, location=O + Vector((x, y, 0.035)))
            pied = bpy.context.object; _lier(pied, coll); pied.data.materials.append(mat("PiedNoyer", lin("5b3a22"), 0.4))
    terra = boucle(); terra.name = "BoucleTerracotta"; terra.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*lin("c26f4a"), 1)
    cs = boite("CoussinTerracotta", O + Vector((0.45, -0.12, 0.62)), (0.42, 0.14, 0.42), terra, biseau=0.12, coll=coll)
    cs.rotation_euler = (math.radians(-14), math.radians(6), math.radians(-8))
    plaid = boite("Plaid", O + Vector((0.86, 0.12, 0.47)), (0.36, 0.5, 0.05), mat("Plaid", lin("d9a463"), 0.9, sheen=0.6), biseau=0.02, coll=coll)
    plaid.rotation_euler = (0, math.radians(-4), 0)
    pl = plaid.modifiers.new("Tombe", "SIMPLE_DEFORM"); pl.deform_method = "BEND"; pl.angle = math.radians(140); pl.deform_axis = "Y"
    # griffures : un patch devant le bloc d'accoudoir gauche porte les entailles sombres et les fils tirés
    zone = O + Vector((-0.86, 0.442, 0.30))
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=24, size=1.0, location=zone, rotation=(math.radians(90), 0, 0))
    patch = bpy.context.object; patch.name = "Griffures"; _lier(patch, coll); patch.scale = (0.2, 0.26, 1)
    m = bpy.data.materials.new("Entailles"); m.use_nodes = True; nt = m.node_tree; L = nt.links
    b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin("8f7a5f"), 1); b.inputs["Roughness"].default_value = 1.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mix = nt.nodes.new("ShaderNodeMixShader")
    uv = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    onde = nt.nodes.new("ShaderNodeTexWave"); onde.bands_direction = "X"; onde.inputs["Scale"].default_value = 9; onde.inputs["Distortion"].default_value = 3
    seuil = nt.nodes.new("ShaderNodeMath"); seuil.operation = "GREATER_THAN"; seuil.inputs[1].default_value = 0.8
    centre = nt.nodes.new("ShaderNodeVectorMath"); centre.operation = "DISTANCE"; centre.inputs[1].default_value = (0.5, 0.5, 0)
    bord = nt.nodes.new("ShaderNodeMapRange"); bord.inputs["From Min"].default_value = 0.5; bord.inputs["From Max"].default_value = 0.25
    fois = nt.nodes.new("ShaderNodeMath"); fois.operation = "MULTIPLY"
    L.new(uv.outputs["UV"], onde.inputs["Vector"]); L.new(onde.outputs["Fac"], seuil.inputs[0])
    L.new(uv.outputs["UV"], centre.inputs[0]); L.new(centre.outputs["Value"], bord.inputs["Value"])
    L.new(seuil.outputs[0], fois.inputs[0]); L.new(bord.outputs[0], fois.inputs[1])
    L.new(fois.outputs[0], mix.inputs["Fac"]); L.new(tr.outputs[0], mix.inputs[1]); L.new(b.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    patch.data.materials.append(m)
    fil = mat("FilBoucle", lin("ece2d0"), 0.9, sheen=0.6); patch.data.materials.append(fil)
    ps = patch.modifiers.new("Fils", "PARTICLE_SYSTEM").particle_system.settings
    ps.type = "HAIR"; ps.count = 700; ps.hair_length = 0.07; ps.material = 2
    ps.root_radius = 0.0013; ps.tip_radius = 0.0006; ps.radius_scale = 1.0; ps.length_random = 0.75
    ps.child_type = "SIMPLE"; ps.rendered_child_count = 3; ps.child_radius = 0.004
    ps.kink = "CURL"; ps.kink_amplitude = 0.007; ps.kink_frequency = 5; ps.roughness_endpoint = 0.012; ps.roughness_2 = 0.006
    ps.hair_step = 6; ps.render_step = 5
    return {"collection": coll, "accoudoir_g": O + Vector((-0.86, 0.45, 0.32)), "assise": O + Vector((-0.45, 0.1, 0.48))}


# ---------- le salon ----------
def construire_salon(sc, mur_y=-1.25, largeur=6.0, fenetre_x=1.9):
    coll = bpy.data.collections.new("Salon"); sc.collection.children.link(coll)
    # parquet en bâtons rompus : escalier de lames L x l (horizontale puis verticale), réseau décalé de (L, -L),
    # le tout tourné de 45°. Joint de 2 mm entre les lames, teinte légèrement différente par lame.
    bm = bmesh.new(); couleur = bm.loops.layers.color.new("Teinte"); rnd = random.Random(4)
    L_, l_, h = 0.6, 0.1, 0.002
    rot = Matrix.Rotation(math.radians(45), 2)
    def lame(x0, x1, y0, y1):
        coins = [rot @ Vector(c) for c in ((x0 + h, y0 + h), (x1 - h, y0 + h), (x1 - h, y1 - h), (x0 + h, y1 - h))]
        if not all(abs(c.x) < largeur / 2 + 0.6 and mur_y - 0.6 < c.y < 4.5 for c in coins):
            return
        f = bm.faces.new([bm.verts.new((c.x, c.y, 0.0)) for c in coins]); t = 0.82 + rnd.random() * 0.3
        for lo in f.loops: lo[couleur] = (t, t * 0.97, t * 0.93, 1)
    for m in range(-12, 13):
        for k in range(-70, 71):
            x, y = k * l_ + m * L_, k * l_ - m * L_
            lame(x, x + L_, y, y + l_)
            lame(x, x + l_, y + l_, y + l_ + L_)
    me = bpy.data.meshes.new("Parquet"); bm.to_mesh(me); bm.free()
    parquet = bpy.data.objects.new("Parquet", me); coll.objects.link(parquet)
    mpq = mat("Chene", lin(CHENE), 0.42); nt = mpq.node_tree
    at = nt.nodes.new("ShaderNodeVertexColor"); at.layer_name = "Teinte"
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs["Factor"].default_value = 1.0
    mul.inputs["A"].default_value = (*lin(CHENE), 1)
    nt.links.new(at.outputs["Color"], mul.inputs["B"]); nt.links.new(mul.outputs["Result"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    me.materials.append(mpq)
    boite("Joints", (0, 0, -0.003), (largeur + 1, 8, 0.004), mat("Joint", lin("6b4f35"), 0.8), coll=coll)
    # mur crème, plinthe, moulures en cadres, fenêtre à gauche
    mm = mat("Mur", lin(MUR), 0.9); mo = mat("Moulure", lin("f7f1e8"), 0.7)
    boite("Mur", (0, mur_y - 0.02, 2.0), (largeur, 0.04, 4.0), mm, coll=coll)
    boite("Plinthe", (0, mur_y + 0.01, 0.06), (largeur, 0.02, 0.12), mo, coll=coll)
    boite("Cimaise", (0, mur_y + 0.01, 0.92), (largeur, 0.025, 0.035), mo, coll=coll)
    for x0 in (-0.6, 0.5, 1.6):
        for (z0, z1) in ((0.2, 0.8), (1.05, 2.7)):
            w = 0.9
            for (c, t) in (((x0, z0), (w, 0.025)), ((x0, z1), (w, 0.025))):
                boite("Cadre", (c[0], mur_y + 0.012, c[1]), (t[0], 0.02, t[1]), mo, coll=coll)
            for xx in (x0 - w / 2, x0 + w / 2):
                boite("Cadre", (xx, mur_y + 0.012, (z0 + z1) / 2), (0.025, 0.02, z1 - z0), mo, coll=coll)
    # fenêtre : trou lumineux dans le mur, menuiseries blanches
    fx = fenetre_x
    ciel = mat("Ciel", (1, 1, 1), 1.0); cb = ciel.node_tree.nodes["Principled BSDF"]
    cb.inputs["Emission Color"].default_value = (*lin("ffe4bf"), 1); cb.inputs["Emission Strength"].default_value = 6.0
    jour = boite("Jour", (fx, mur_y - 0.06, 1.4), (1.1, 0.01, 2.4), ciel, coll=coll)
    jour.visible_shadow = False   # le ciel se voit mais laisse passer le soleil
    for xx in (fx - 0.55, fx, fx + 0.55):
        boite("Montant", (xx, mur_y + 0.0, 1.4), (0.05, 0.06, 2.4), mo, coll=coll)
    for zz in (0.2, 1.0, 1.8, 2.6):
        boite("Traverse", (fx, mur_y + 0.0, zz), (1.1, 0.06, 0.05), mo, coll=coll)
    mur = bpy.data.objects["Mur"]
    trou = boite("TrouFenetre", (fx, mur_y - 0.02, 1.4), (1.1, 0.2, 2.4), mm, coll=coll); trou.hide_render = True; trou.hide_viewport = True
    bo = mur.modifiers.new("Fenetre", "BOOLEAN"); bo.operation = "DIFFERENCE"; bo.object = trou
    # lumière : soleil de fin d'après-midi par la fenêtre, appoint doux
    vers = Vector((-0.55 * (1 if fx > 0 else -1), 0.55, -0.62)).normalized()   # le soleil entre par la fenêtre
    bpy.ops.object.light_add(type="SUN", rotation=vers.to_track_quat("-Z", "Y").to_euler())
    soleil = bpy.context.object; _lier(soleil, coll); soleil.data.energy = 6.5; soleil.data.color = (1.0, 0.76, 0.52); soleil.data.angle = math.radians(3)
    bpy.ops.object.light_add(type="AREA", location=(0.0, 2.8, 2.4), rotation=(math.radians(58), 0, math.radians(180)))
    app = bpy.context.object; _lier(app, coll); app.data.energy = 45; app.data.size = 3.0; app.data.color = (1.0, 0.86, 0.72)
    return {"collection": coll, "sol": parquet, "mur": mur, "soleil": soleil, "mur_y": mur_y}
