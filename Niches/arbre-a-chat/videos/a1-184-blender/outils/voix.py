"""Voix off locale et gratuite (Piper, voix d'homme fr_FR-tom-medium).

Usage : python voix.py <variante A|B|C> <dossier>
Écrit v0.wav (l'accroche de la variante) puis v1.wav à v3.wav (le corps commun), 48 kHz mono,
sans silence de début ni de fin. Une phrase plus longue que sa fenêtre de plans_table est
accélérée jusqu'à x1,15 ; au-delà, le script s'arrête en nommant la phrase.
"""
import sys, wave, pathlib, subprocess, tempfile, shutil
import piper
from piper import PiperVoice, SynthesisConfig
from plans_table import ACCROCHES, VOIX

H = pathlib.Path(__file__).parent
MODELE = H.parent / "assets" / "voix" / "fr_FR-tom-medium.onnx"
ACCEL_MAX = 1.15
# débit naturel : accélérée, la voix mange les chiffres (Whisper entendait « 114 24 cm ») ; noise_w_scale 0 fige la durée,
# sinon la même phrase varie de 0,2 s d'un tirage à l'autre
DEBIT = SynthesisConfig(length_scale=1.0, noise_w_scale=0.0)


def donnees_espeak():
    """La roue piper-tts 1.8 range ses données espeak dans un dossier imbriqué que la bibliothèque ne lit pas
    (elle retombe sur le chemin de la machine de build) : on en garde une copie à plat à côté du modèle."""
    plat = MODELE.parent / "espeak-ng-data"
    if not (plat / "phontab").exists():
        src = pathlib.Path(piper.__file__).parent / "espeak-ng-data"
        if not (src / "phontab").exists():
            src = src / "espeak-ng-data"
        shutil.copytree(src, plat, ignore=shutil.ignore_patterns("espeak-ng-data"), dirs_exist_ok=True)
    return plat


def duree(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def phrases(variante):
    return [("v0", 0.1, 2.9, ACCROCHES[variante])] + [(v["id"], v["debut"], v["fin"], v["texte"]) for v in VOIX]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def main(variante, dossier):
    dossier = pathlib.Path(dossier); dossier.mkdir(parents=True, exist_ok=True)
    voix = PiperVoice.load(str(MODELE), espeak_data_dir=str(donnees_espeak()))
    with tempfile.TemporaryDirectory() as tmp:
        for ident, debut, fin, texte in phrases(variante):
            brut = pathlib.Path(tmp) / f"{ident}-brut.wav"; net = pathlib.Path(tmp) / f"{ident}-net.wav"
            with wave.open(str(brut), "wb") as w:
                voix.synthesize_wav(texte, w, syn_config=DEBIT)
            ffmpeg("-i", str(brut), "-af",
                   # rognage des bords seulement : stop_periods couperait la phrase au premier silence interne
                   "silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,"
                   "areverse,silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,areverse",
                   "-ar", "48000", "-ac", "1", str(net))
            fenetre = fin - debut; d = duree(net)
            sortie = dossier / f"{ident}.wav"
            if d <= fenetre:
                net.replace(sortie)
            elif d / fenetre <= ACCEL_MAX:
                # marge de 1 % sur le tempo, puis coupe dure à la fenêtre : atempo arrondit à quelques ms près
                ffmpeg("-i", str(net), "-af", f"atempo={d / fenetre * 1.01:.4f}", "-t", f"{fenetre:.3f}", str(sortie))
            else:
                sys.exit(f"{ident} trop long : {d:.2f} s pour {fenetre:.2f} s ({texte})")
            print(ident, f"{duree(sortie):.2f}s / {fenetre:.2f}s", texte, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
