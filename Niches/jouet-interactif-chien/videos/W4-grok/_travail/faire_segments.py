"""Écrit segments.json (W4) : un segment Grok de 1 s entre deux clés d'un même plan."""
import json
PRE = ("Handheld smartphone video, one continuous shot, no cuts, no zoom, no camera rotation, no reframing. "
       "The same curly chocolate-brown doodle dog and the same small reddish-brown ball toy on its thin brown rope as in the first frame. "
       "@image1 is the exact last frame of this clip. @image2 is the exact frame reached halfway through the clip. ")
PRE_MOBILE = ("Handheld smartphone video, one continuous shot, no cuts, no zoom, no camera rotation. "
       "The same curly chocolate-brown doodle dog and the same small reddish-brown ball toy on its thin brown rope as in the first frame. "
       "@image1 is the exact last frame of this clip. @image2 is the exact frame reached halfway through the clip. ")
SUF = (" The toy stays a solid round ball at the end of a thin rope, never stretches, never merges into the rope; the rope stays thin. "
       "Same chocolate dog, coat entirely chocolate to the tail tip. End exactly on @image1. "
       "Real dog, natural fast playful motion, no morphing, no extra dog, no extra toy, no text, no captions.")
A1 = "Living room corner: cream wall with a white window blind at the top left, a green plant on a small dark wooden stand at the right, mauve-beige carpet. "
A2 = "Cream wall with a framed mirror at the top, a wooden shelf and a green plant on a small dark wooden stand at the right, mauve-beige carpet. "
B = "Light grey carpet, white armchairs and a dark sofa in the background. "
A3 = "Cream wall with a large white window blind at the top and a green plant on a small dark wooden stand at the right, mauve-beige carpet. "
S = [
 ("A1", 0, 9, 4, False, PRE, A1 + "Camera almost still. Start: the dog lies curled at the base of the wall right of center, its head at the toy lying against the baseboard to its left. The dog rolls onto its belly and stretches out low toward the LEFT, front paws reaching for the ball, as in @image2, and ends lying flat and stretched, facing left, mouth on the ball, as in @image1."),
 ("A2", 9, 18, 13, False, PRE, A1 + "Camera almost still, drifting very slightly down. Start: the dog lies flat on its belly at the base of the wall, stretched toward the left, mouth on the ball. It wriggles forward and slides to the left and slightly toward the camera, dragging the toy, as in @image2, then swings its hindquarters around and ends crouched left of center, front legs stretched forward, mouth on the ball, as in @image1."),
 ("A3", 18, 27, 22, False, PRE, A1 + "Camera almost still. Start: the dog crouched left of center, front legs stretched forward, mouth on the toy. It springs up and hops to the RIGHT, the toy left on the carpet at its left, as in @image2, then trots back up to the base of the wall and ends hunched low against the baseboard in the center, head down on the toy, as in @image1."),
 ("A4", 27, 36, 31, True, PRE, A1 + "Camera almost still. Start: the dog hunched low against the baseboard in the center, head down on the toy. It rears up on its hind legs, head high, the ball on the carpet between its front legs, as in @image2, twists to the right, drops back down and lunges toward the lower left, ending with front legs stretched forward and back legs splayed in the middle of the carpet, as in @image1. The toy is out of sight at the end."),
 ("B1", 37, 45, 41, False, PRE, A2 + "Camera almost still. Start: the dog lies on its belly right of center, facing left, the toy on the carpet in front of it with its rope stretched to the left. It pulls at the toy and wriggles LEFT and up toward the wall, as in @image2, ending low at the base of the wall left of center, the ball in front of it against the baseboard, as in @image1."),
 ("B2", 45, 54, 49, False, PRE, A2 + "Camera almost still. The dog stays at the base of the wall left of center, below the plant stand, chewing and pawing the toy; it gets up on its legs and turns its back half toward the camera, head against the wooden stand, the thin rope lying on the carpet at its left, as in @image2, ending as in @image1."),
 ("B3", 54, 62, 58, True, PRE, A2 + "Camera almost still. The dog stays at the base of the wall left of center below the plant stand, back to the camera, head down against the stand, chewing the toy between its front paws, only small movements; only the thin rope shows on the carpet at its left. Ends as in @image1."),
 ("C1", 63, 77, 70, True, PRE, B + "A black wooden chair at the right. Camera almost still, very slight handheld drift. The dog lies in a play bow at the left, front legs stretched forward flat on the carpet, chewing; it slowly settles lower onto its belly, as in @image2, with small head movements only. The small brown toy on the carpet to the right of the dog stays still and unchanged. Ends as in @image1."),
 ("D1", 78, 86, 82, False, PRE_MOBILE, B + "The phone moves slowly forward toward the dog. Start: the dog far away in the upper left, crouched, the toy lying on the carpet to its right with the rope curving up. The dog creeps to the RIGHT toward the toy, as in @image2, and stands over it, head down, as in @image1."),
 ("D2", 86, 94, 90, False, PRE_MOBILE, B + "The phone moves forward and tilts down quickly toward the dog, with motion blur. The dog stands near the toy in the middle of the frame, head down, steps around it and paws at the ball; the rope lies diagonally to the right of the ball. As the phone gets closer the dog grows larger in the frame, as in @image2, ending head down over the ball, as in @image1."),
 ("D3", 94, 102, 98, True, PRE_MOBILE, B + "The phone stays close and pans quickly to the LEFT, a wooden cabinet coming into view at the left edge. The dog grabs the toy and drags it to the LEFT, walking left with long steps, the thin rope trailing to the left, as in @image2, ending as in @image1."),
 ("E1", 103, 112, 107, False, PRE, A2 + "Camera almost still. Start: the dog lies on its side at the base of the wall left of the plant stand, pawing the toy against the baseboard. It rolls up and sits up, facing the toy at the stand, as in @image2, then lowers its chest again, lying low at the wall, as in @image1."),
 ("E2", 112, 122, 117, False, PRE, A2 + "Camera almost still. Start: the dog lies low at the base of the wall left of center, the toy rope along the baseboard. It rolls and jumps up, as in @image2, and bounds to the RIGHT, ending standing right of center facing left, as in @image1."),
 ("E3", 122, 133, 126, True, PRE, A2 + "Camera pans slowly to the left. Start: the dog stands right of center facing left. It pounces forward to the LEFT and lies stretched on the carpet, mouth near the ball against the baseboard, as in @image2, then gets up and creeps toward the toy at the left, ending in a crouch with one front leg raised, as in @image1."),
 ("F1", 134, 141, 136, False, PRE, A3 + "Camera almost still. Start: the dog lunges low toward the toy against the baseboard. It lies flat, stretched along the wall, mouth on the ball, the thin rope stretched to the left, as in @image2, then pushes up and sits up tall on its haunches near the wall right of center, ending as in @image1."),
 ("F2", 141, 150, 147, False, PRE, A3 + "Camera almost still. Start: the dog sits up on its haunches near the wall right of center. It drops down and walks to the LEFT across the carpet with long, low stalking steps, as in @image2, ending in the center walking left, as in @image1. The toy lies against the baseboard at the far left."),
 ("F3", 150, 160, 155, True, PRE, A3 + "Camera almost still. Start: the dog stalks LEFT in the center. It drops onto its belly, lying flat with its head low, as in @image2, then springs back up onto its legs facing left, ending as in @image1. The toy lies against the baseboard at the far left."),
]
out = []
for sid, a, b, m, dern, pre, txt in S:
    out.append({"id": sid, "a": a, "b": b, "prompt": pre + txt + SUF, "clip": f"clips/{sid}.mp4", "dernier": dern,
                "refs": [f"cles/cle-{b:05d}.png", f"cles/cle-{m:05d}.png"], "essai": 1})
json.dump(out, open("segments.json", "w"), indent=1, ensure_ascii=False)
# contrôle : couverture des 161 images, aucun segment à travers une coupure
coupures = [0, 37, 63, 78, 103, 134, 161]
couvert = set()
for s in out:
    assert not any(s["a"] < c <= s["b"] for c in coupures), s["id"]
    couvert |= set(range(s["a"], s["b"] + (1 if s["dernier"] else 0)))
assert couvert == set(range(161)), sorted(set(range(161)) - couvert)
print(len(out), "segments,", 2.4 * len(out), "credits")
