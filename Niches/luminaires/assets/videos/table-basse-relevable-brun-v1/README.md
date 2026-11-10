# Video: brown lift-top coffee table (v1, 2026-10-20)

**Live on the product** (draft) `table-basse-relevable-extensible-rangement`: `video-F-seedance-15s-sans-son.mp4`, position 2 of the carousel, right after image 1. Chosen by Raji on 2026-10-20 around 02:50. Uploaded with `Niches/luminaires/build-media/ajouter_video.py`.

- One 15 s shot, square 960 × 960 (720p), audio track removed with `ffmpeg -an -c:v copy`.
- Model: **Seedance 2.0, fast mode, 720p** on Higgsfield (Starter plan), 37.5 credits. Start image `images/cle-fermee-vide.png`, plus two reference images: `images/cle-deux-plateaux-leves-vide.png` (both tops raised, small panel in the middle, empty box) and `images/cle-depliee-vide.png` (dining position).
- The camera arcs around the table for the whole shot (Raji wanted the movement made by the model, not added in editing).
- Room: the living room of the carousel `table-basse-relevable-brun-v1` (Raji: « tu peux utiliser le même salon que le carrousel »).
- Known flaw, accepted by Raji: between 9.5 and 11 s, the big top tilts up like a lid before landing unfolded, instead of opening like a book.

## What failed, and why

1. `plan-A-fermee-a-depliee.mp4` (MiniMax H3, start + end image): skipped the both-tops-raised position.
2. `secours-3-positions-20s-sans-son.mp4` (two MiniMax shots joined): the storage contents vanished during the unfolding. Raji then asked for no objects at all.
3. `video-3-positions-20s-sans-son.mp4` (second half redone): almost static camera. Raji: « la vidéo n'est pas animée, elle ne bouge pas ».
4. `rejetees/` (MiniMax, references only, 15 s): top standing vertical, the room changed.
5. `video-D-15s-camera-sans-son.mp4` (MiniMax, start image only, free camera): small panel far too large, end deformed.
6. `video-E-seedance-15s-sans-son.mp4` (Seedance, first try): the camera stopped, and the box shrank during the unfolding.

Lesson: no model available here gets the book-like unfolding of the top right. The fold always passes through a tilted-lid moment. MiniMax H3 refuses to mix `start_image`/`end_image` with `image_references`; Seedance 2.0 accepts it.
