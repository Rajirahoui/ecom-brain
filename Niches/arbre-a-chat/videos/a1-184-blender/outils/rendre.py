"""Rend un plan du film « Votre canapé ne mérite pas ça ».

Lancer : [MOTEUR=eevee] Blender -b -P outils/rendre.py -- <dossier projet> <plan s1..s7> fixe|seq [échantillons] [dernière image]
  fixe : rendus/fixes/<plan>.png, image du milieu du plan
  seq  : rendus/seq/<plan>/0001.png ... une image par image du plan (30 i/s)

Chaque plan est une scène complète (salon, canapé, A1, chat) dont l'image 1 est la première du plan.
Le nombre d'images vient de plans_table, source unique des temps.
"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from mathutils import Vector
import chat, decor
from plans_table import PLANS, images

argv = sys.argv[sys.argv.index("--") + 1:]
PROJET, PLAN, MODE = argv[0], argv[1], argv[2]
ECH = int(argv[3]) if len(argv) > 3 else 24
FIN = int(argv[4]) if len(argv) > 4 else None   # seq : s'arrêter à cette image (mesure de cadence)
A1_POS = Vector((-0.75, -0.95, 0)); CANAPE_POS = Vector((0.75, -0.45, 0))


MOTEUR = os.environ.get("MOTEUR", "cycles")   # eevee : temps réel, ~1 s par image, fourrure plus simple


def reglages(sc, n, flou):
    if MOTEUR == "eevee":
        sc.render.engine = "BLENDER_EEVEE"
        sc.eevee.taa_render_samples = ECH; sc.eevee.use_raytracing = True
        sc.eevee.use_shadows = True
    else:
        sc.render.engine = "CYCLES"; sc.cycles.device = "GPU"
        pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "METAL"; pr.get_devices()
        for d in pr.devices: d.use = True
        sc.cycles.samples = ECH; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, n
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = -0.4
    sc.render.use_motion_blur = flou; sc.render.motion_blur_shutter = 0.5
    sc.render.use_persistent_data = True   # le décor fixe (et ses poils) n'est pas reconstruit à chaque image
    w = bpy.data.worlds.new("Monde"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.9, 0.8, 0.7, 1); bg.inputs["Strength"].default_value = 0.25


def camera(sc, pos, cible, focale, f_stop, mise_au_point):
    bpy.ops.object.camera_add(location=pos); cam = bpy.context.object; sc.camera = cam
    cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = focale; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = f_stop
    cam.data.dof.focus_distance = (Vector(mise_au_point) - Vector(pos)).length
    # lumière douce de face, portée par la caméra : le pelage sombre du chat reste lisible
    bpy.ops.object.light_add(type="AREA", location=(0, 0.35, 0.25)); lum = bpy.context.object
    lum.data.energy = 18; lum.data.size = 0.8; lum.data.color = (1.0, 0.88, 0.76)
    lum.parent = cam; lum.rotation_euler = (math.radians(-35), 0, 0)
    return cam


def cle_camera(cam, f, pos, cible):
    cam.location = pos; cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)


def un_chat(sc, pos, cap_deg):
    ch = chat.construire_chat(sc, pos); ch["racine"].rotation_euler.z = math.radians(cap_deg)
    bpy.context.view_layer.update(); return ch


def visage(ch, sc, f):
    sc.frame_set(f); return (ch["yeux"][0].matrix_world.translation + ch["yeux"][1].matrix_world.translation) / 2


# ---------- les plans : chacun pose la caméra et les clés, rend l'image où viser la mise au point ----------
ZONE = CANAPE_POS + Vector((-0.86, 0.45, 0.32))     # avant de l'accoudoir griffé, à hauteur de patte
ASSIS_S2 = Vector((ZONE.x + 0.34, ZONE.y + 0.24, 0.0))


def s1(sc, d, n):
    """Gros plan de profil : assis devant l'accoudoir, il y plante ses griffes, les fils se tirent."""
    ch = un_chat(sc, Vector((ZONE.x, ZONE.y + 0.25, 0.0)), 180)
    chat.assis(ch, 1); chat.queue(ch, 1, n)
    chat.griffer(ch, 2, n, ZONE + Vector((0, 0.01, 0.0)), course=0.12)
    # sur le côté, devant la tête : la patte sur le patch griffé, le museau en amorce
    camera(sc, ZONE + Vector((-0.4, 0.13, 0.06)), ZONE + Vector((0.0, 0.03, 0.0)), 50, 2.8, ZONE + Vector((0, 0.03, 0)))


def s2(sc, d, n):
    """Plan moyen : l'accoudoir abîmé à côté de lui, il se retourne vers nous, oreilles basses."""
    ch = un_chat(sc, ASSIS_S2, 34)
    chat.assis(ch, 1); chat.queue(ch, 1, n, 10)
    chat.tete_vers(ch, 1, -50, 0); chat.tete_vers(ch, 12, 0, -10); chat.oreilles(ch, 1, False); chat.oreilles(ch, 12, True)
    chat.cligner(ch, 20)
    camera(sc, ZONE + Vector((-0.12, 0.95, 0.2)), ZONE + Vector((0.16, 0.12, 0.0)), 35, 3.2, visage(ch, sc, 16))


def s3(sc, d, n):
    """Même axe : il bondit hors champ, flou de mouvement."""
    ch = un_chat(sc, ASSIS_S2, 34)
    chat.assis(ch, 1); chat.oreilles(ch, 1, True)
    chat.saut(ch, 6, 20, ASSIS_S2, ASSIS_S2 + Vector((-1.0, 0.45, 0.0)))
    cam = camera(sc, ZONE + Vector((-0.12, 0.95, 0.2)), ZONE + Vector((0.16, 0.12, 0.0)), 35, 3.2, ASSIS_S2 + Vector((0, 0, 0.25)))
    cle_camera(cam, 1, ZONE + Vector((-0.12, 0.95, 0.2)), ZONE + Vector((0.16, 0.12, 0.0)))
    cle_camera(cam, n, ZONE + Vector((-0.2, 0.85, 0.2)), ZONE + Vector((-0.05, 0.2, 0.0)))


def s4(sc, d, n):
    """L'A1 seul dans la lumière : la caméra monte du pied au sommet."""
    c = A1_POS
    cam = camera(sc, c + Vector((0.25, 2.0, 0.25)), c + Vector((0, 0, 0.35)), 35, 4.0, c + Vector((0, 0.1, 0.9)))
    cle_camera(cam, 1, c + Vector((0.25, 2.0, 0.25)), c + Vector((0, 0, 0.35)))
    cle_camera(cam, n, c + Vector((0.15, 1.75, 1.75)), c + Vector((0, 0, 1.55)))


def s5(sc, d, n):
    """Gros plan : il griffe le poteau sisal, à deux pattes."""
    p = d["a1"]["poteau_griffe"]
    ch = un_chat(sc, Vector((p.x, p.y + 0.24, 0.0)), 180)    # assez loin pour que les pattes se tendent
    chat.assis(ch, 1); chat.queue(ch, 1, n); chat.tete_vers(ch, 1, 0, 12)
    chat.griffer(ch, 4, n - 4, Vector((p.x, p.y + 0.01, 0.32)))
    # profil, assez loin pour voir pattes et poteau ; à cette profondeur, les marches de l'A1 ne passent pas devant
    camera(sc, Vector((p.x - 0.9, p.y + 0.08, 0.28)), Vector((p.x, p.y + 0.14, 0.27)), 35, 3.2, Vector((p.x, p.y + 0.1, 0.3)))


def s6(sc, d, n):
    """Au sommet, assis en roi : clignement lent, le pompon se balance."""
    som = d["a1"]["sommet"]
    ch = un_chat(sc, som, 12)
    chat.assis(ch, 1); chat.tete_vers(ch, 1, 20, 0); chat.tete_vers(ch, 40, -10, 5); chat.queue(ch, 1, n, 8); chat.cligner(ch, 24, lent=True)
    piv = d["a1"]["pompons"][0]
    for f in range(1, n + 1, 2):
        piv.rotation_euler.x = math.radians(14) * math.exp(-f / 50) * math.sin(f / 5.0); piv.keyframe_insert("rotation_euler", frame=f)
    camera(sc, som + Vector((0.35, 1.45, 0.05)), som + Vector((0.0, 0.0, 0.3)), 50, 2.8, visage(ch, sc, 1))


def s7(sc, d, n):
    """Plan large calme : canapé flou devant, lui en haut de l'arbre."""
    som = d["a1"]["sommet"]
    ch = un_chat(sc, som, 20)
    chat.assis(ch, 1); chat.queue(ch, 1, n, 6); chat.cligner(ch, 30, lent=True)
    cam = camera(sc, Vector((1.35, 2.1, 0.75)), Vector((-0.55, -0.9, 1.15)), 28, 2.8, som)
    cle_camera(cam, 1, Vector((1.35, 2.1, 0.75)), Vector((-0.55, -0.9, 1.15)))
    cle_camera(cam, n, Vector((1.25, 1.95, 0.8)), Vector((-0.6, -0.9, 1.2)))


# flou de mouvement seulement sur le bond : ailleurs Blender le coupe sur le chat (topologie des poils variable)
def poils_eevee():
    """EEVEE ne sait pas rendre le Principled Hair (mélanine) : le chat sortait noir.
    Chaque Hair BSDF devient un Principled classique ; la mélanine (0 clair, 1 noir) passe par une rampe de couleurs."""
    from commun import lin
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt = m.node_tree
        for hb in [n for n in nt.nodes if n.bl_idname == "ShaderNodeBsdfHairPrincipled"]:
            pb = nt.nodes.new("ShaderNodeBsdfPrincipled")
            pb.inputs["Roughness"].default_value = 0.5; pb.inputs["Sheen Weight"].default_value = 0.6
            if hb.parametrization == "MELANIN":
                rampe = nt.nodes.new("ShaderNodeValToRGB"); e = rampe.color_ramp.elements
                e[0].position, e[0].color = 0.1, (*lin("e3b780"), 1); e[1].position, e[1].color = 0.92, (*lin("2b1a10"), 1)
                mi = e.new(0.62); mi.color = (*lin("6e4428"), 1)
                lien = hb.inputs["Melanin"].links
                if lien: nt.links.new(lien[0].from_socket, rampe.inputs["Fac"])
                else: rampe.inputs["Fac"].default_value = hb.inputs["Melanin"].default_value
                nt.links.new(rampe.outputs["Color"], pb.inputs["Base Color"])
            else:
                pb.inputs["Base Color"].default_value = hb.inputs["Color"].default_value
            for l in list(hb.outputs[0].links):
                nt.links.new(pb.outputs[0], l.to_socket)
            nt.nodes.remove(hb)


PLANS_FN = {"s1": (s1, False), "s2": (s2, False), "s3": (s3, True), "s4": (s4, False),
            "s5": (s5, False), "s6": (s6, False), "s7": (s7, False)}

if __name__ == "__main__":
    plan = next(p for p in PLANS if p["id"] == PLAN)
    a, b = images(plan); n = b - a + 1
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    fn, flou = PLANS_FN[PLAN]
    reglages(sc, n, flou)
    d = {"salon": decor.construire_salon(sc), "a1": decor.construire_a1(sc, A1_POS), "canape": decor.construire_canape(sc, CANAPE_POS)}
    fn(sc, d, n)
    if MOTEUR == "eevee":
        poils_eevee()
        # le temps d'une image part dans le recalcul des poils (~1 million de brins) : 4 fois moins, un peu plus épais
        for ps in bpy.data.particles:
            ps.rendered_child_count = max(3, ps.rendered_child_count // 4); ps.root_radius *= 1.6
    if flou:   # le flou de déformation des poils fait planter Metal (erreur 5) : on garde le flou de déplacement
        for o in sc.objects:
            if o.type in ("MESH", "CURVE"): o.cycles.use_deform_motion = False
    if MODE == "fixe":
        sc.frame_set(n // 2 + 1)
        sc.render.filepath = os.path.join(PROJET, "rendus", "fixes", f"{PLAN}.png")
        bpy.ops.render.render(write_still=True)
    else:
        sc.render.filepath = os.path.join(PROJET, "rendus", "seq", PLAN, "####")
        sc.render.image_settings.file_format = "PNG"
        if FIN: sc.frame_end = FIN
        bpy.ops.render.render(animation=True)
    print("RENDU_OK", PLAN, MODE, n, flush=True)
