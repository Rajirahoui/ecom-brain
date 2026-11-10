# Video: brown lift-top coffee table, section version (v2, 2026-10-21)

**Final file:** `video-section-16x9.mp4`. It is 15.1 s, 1280 × 720, 24 fps, with no sound. It was made for a full-width video section on the product page `table-basse-relevable-extensible-rangement`. That section does not exist in the Estrora theme yet.

Raji's brief: copy the way a pib.eu oval-table video is filmed (`~/Downloads/table-ovale-en-bois-teinte-noyer-8-personnes-ligna.mp4`, 8 shots on a gimbal). Each cut shows the table in its next position. The change from one position to the next is never shown.

| Shot | Position | Camera (copied from the pib video) | File |
|---|---|---|---|
| 1 | closed | wide, eye level, glides right and arcs (pib 0–3.3 s) | `plan-1-fermee-brut.mp4` |
| 2 | both tops raised | moves forward and down past the front corner, ends close and high (pib 3.3–7.4 s) | `plan-2-plateaux-leves-brut.mp4` |
| 3 | unfolded (dining) | low angle, slow arc to the right (pib 7.4–11.4 s) | `plan-3-depliee-brut.mp4` |

## How it was made

- **Start images.** The three square key images of v1 (`../table-basse-relevable-brun-v1/images/cle-*-vide.png`) were widened to 16:9 in the ChatGPT app (Chat, « Créer une image », Pro), one chat per image. The results are in `images/cle-169-*.png`, and Raji checked them before any generation. The table matches the originals. The TV stand changes a little from one image to the next.
- **Video.** Each shot was made on Higgsfield with Seedance 2.0, fast mode, 720p, 16:9, 5 s, no audio, at 12.5 credits per shot. Each shot got its start image plus the matching pib clip as `video_references`, for the camera move only. Each prompt says « copy only the camera movement… no logo, no watermark, no text, no people ».
- **Edit.** `./montage.sh` joins the three shots with a clean dip to black. At each cut, the outgoing shot fades to black over 0.42 s, black holds for 0.12 s, and the next shot fades in over 0.42 s. The first frame is the plain image, with no fade, and the video fades to black over 0.7 s at the end. History of the transition on 2026-10-21: first hard cuts. Then Raji asked for « une coupure propre en mode fond noir… une sorte de brume… un truc qui fait premium », and the cut got a blur and a light haze. Then he said « retire le blur, c'est un peu trop » and « au début, je veux pas de transition ». The settings sit at the top of the script.

## What went wrong

- The first take of shot 2 copied the « pib | pib.eu » watermark from the reference clip (`plan-2-plateaux-leves-REJETE-logo-pib.mp4`), and 12.5 credits were lost. The redo used a reference cropped so that neither the logo nor the painting of a woman is in frame. Shots 1 and 3 used uncropped clips and came out clean.
- Seedance does not start exactly on the start image: Higgsfield sends it as a reference image when a video reference is attached. This is fine because the shots are joined by cuts.
- In shot 1, a white vase shows under the table during the first 2 s, then the box hides it.
- In shot 3, a tripod floor lamp disappears during the arc.
- A square crop for mobile does not work: at the end of shot 2 the table fills almost the whole width.

Total Higgsfield cost: 50 credits (4 shots × 12.5). The balance after this video is 5 credits.
