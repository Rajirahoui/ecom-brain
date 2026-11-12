"""Masque du jouet d'origine (balle + corde) sur les 127 images du GIF avec SAM2.
Usage : python seg_jouet.py  -> _travail/masques-jouet/00000.png ... (255 = jouet)"""
import os, glob
import numpy as np, torch
from PIL import Image
from transformers import Sam2VideoModel, Sam2VideoProcessor

ICI = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(ICI, "../W1-exact/_travail")
SORTIE = os.path.join(ICI, "_travail/masques-jouet")
frames = [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{EX}/frames-gif/*.jpg"))]
H, W = frames[0].height, frames[0].width
dev = "mps" if torch.backends.mps.is_available() else "cpu"
ckpt = "facebook/sam2.1-hiera-large"
model = Sam2VideoModel.from_pretrained(ckpt).to(dev, dtype=torch.float32)
proc = Sam2VideoProcessor.from_pretrained(ckpt)

# clics positifs sur le jouet (balle + corde), coordonnées 400x711, vérifiés sur zoom
CLICS = {
    0:   [[247, 405], [262, 413]],
    56:  [[265, 460], [252, 460]],
    78:  [[165, 605], [150, 602]],
    80:  [[110, 530], [105, 525]],
    99:  [[305, 520], [280, 523]],
    126: [[354, 459], [339, 462]],
}
def centre_chien(f):
    m = np.array(Image.open(f"{EX}/masques-chien/{f:05d}.png")) > 127
    ys, xs = np.where(m)
    return [int(xs.mean()), int(ys.mean())]

sess = proc.init_video_session(video=frames, inference_device=dev, dtype=torch.float32)
for f, pts in CLICS.items():
    tous = pts + [centre_chien(f)]
    labels = [1] * len(pts) + [0]
    proc.add_inputs_to_inference_session(inference_session=sess, frame_idx=f, obj_ids=1,
                                         input_points=[[tous]], input_labels=[[labels]])
    model(inference_session=sess, frame_idx=f)

vus = set()
for sens in (False, True):
    for out in model.propagate_in_video_iterator(sess, reverse=sens):
        m = proc.post_process_masks([out.pred_masks], original_sizes=[[H, W]], binarize=True)[0]
        m = m[0, 0].cpu().numpy().astype(np.uint8) * 255
        i = out.frame_idx
        p = f"{SORTIE}/{i:05d}.png"
        if i in vus:
            m = np.maximum(m, np.array(Image.open(p)))
        Image.fromarray(m).save(p)
        vus.add(i)
print("masques :", len(vus), "/", len(frames))
