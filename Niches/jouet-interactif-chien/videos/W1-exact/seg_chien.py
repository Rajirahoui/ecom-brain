"""Masque du chien sur les 127 images du GIF avec SAM2 (transformers), clics sur plusieurs images.
Usage : python seg_chien.py <dossier_seg>  -> <dossier_seg>/masques/00000.png ... (255 = chien)"""
import sys, os, glob
import numpy as np, torch
from PIL import Image
from transformers import Sam2VideoModel, Sam2VideoProcessor

SEG = sys.argv[1]
os.makedirs(f"{SEG}/masques", exist_ok=True)
frames = [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{SEG}/frames/*.jpg"))]
H, W = frames[0].height, frames[0].width
dev = "mps" if torch.backends.mps.is_available() else "cpu"
ckpt = "facebook/sam2.1-hiera-large"
model = Sam2VideoModel.from_pretrained(ckpt).to(dev, dtype=torch.float32)
proc = Sam2VideoProcessor.from_pretrained(ckpt)

# clics positifs sur le corps du chien (coordonnées en pixels de l'image 400x711)
CLICS = {
    0:   [[150, 385], [125, 400]],
    30:  [[215, 600], [230, 540]],
    60:  [[300, 465], [270, 460]],
    90:  [[195, 440], [200, 470]],
    126: [[280, 430], [300, 440]],
}
sess = proc.init_video_session(video=frames, inference_device=dev, dtype=torch.float32)
for f, pts in CLICS.items():
    proc.add_inputs_to_inference_session(inference_session=sess, frame_idx=f, obj_ids=1,
                                         input_points=[[pts]], input_labels=[[[1] * len(pts)]])
    model(inference_session=sess, frame_idx=f)

vus = set()
for sens in (False, True):
    for out in model.propagate_in_video_iterator(sess, reverse=sens):
        m = proc.post_process_masks([out.pred_masks], original_sizes=[[H, W]], binarize=True)[0]
        m = m[0, 0].cpu().numpy().astype(np.uint8) * 255
        i = out.frame_idx
        p = f"{SEG}/masques/{i:05d}.png"
        if i in vus:  # deuxième passe : union des deux sens
            m = np.maximum(m, np.array(Image.open(p)))
        Image.fromarray(m).save(p)
        vus.add(i)
print("masques :", len(vus), "/", len(frames))
