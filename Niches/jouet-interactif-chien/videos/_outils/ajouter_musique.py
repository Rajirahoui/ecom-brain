"""Ajoute une musique de fond sous la voix d'une créa, au même écart musique/voix que la pub concurrente (20/11, Raji : « crée une
musique ressemblante et mets-la en fond, du même volume que le concurrent, sur les créas avec musique »).

    python -X utf8 ajouter_musique.py <video.mp4> <musique.mp4|mp3> <ecart_dB> <sortie.mp4> [debut_musique_s]

Écart mesuré sur la pub concurrente (`_revue-lucie/fond/ecart-musique-voix.json`) : niveau médian des pauses (musique seule)
moins niveau médian des trames parlées, trames de 100 ms. Ici : même mesure de la voix de NOTRE créa, la musique (rendue
régulière par dynaudnorm, sans voix : générée par Gemini) est réglée pour tomber au même écart. Vidéo copiée telle quelle."""
import subprocess, sys
import numpy as np


def niveaux(f, debut=0.0, duree=None):
    a = ['ffmpeg', '-v', 'error', '-ss', str(debut), '-i', f] + (['-t', str(duree)] if duree else []) + ['-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    x = np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    fr = x[:len(x) // 1600 * 1600].reshape(-1, 1600)
    return 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-7)


def duree(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


REGULIER = 'dynaudnorm=f=300:g=21:m=6,acompressor=threshold=-24dB:ratio=3:attack=20:release=250'


def ajouter(video, musique, ecart, sortie, debut=0.0):
    D = duree(video)
    v = niveaux(video); voix = float(np.median(v[v > np.percentile(v, 50)]))
    # niveau de la musique telle qu'elle sera posée (même traitement « régulier »)
    tmp = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(debut), '-t', f'{D:.3f}', '-i', musique, '-vn', '-af', REGULIER,
                          '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(tmp, np.int16).astype(np.float32) / 32768
    m = 20 * np.log10(np.sqrt((x[:len(x) // 1600 * 1600].reshape(-1, 1600) ** 2).mean(1)) + 1e-7)
    musique_niv = float(np.median(m[m > -60]))
    gain = voix + ecart - musique_niv
    fc = (f'[1:a]atrim=start={debut:.3f}:duration={D:.3f},asetpts=PTS-STARTPTS,{REGULIER},volume={gain:.2f}dB,'
          f'afade=t=in:d=0.4,afade=t=out:st={max(0, D - 1.2):.3f}:d=1.2,aresample=48000[m];'
          f'[0:a]aresample=48000[v];[v][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[o]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video, '-i', musique, '-filter_complex', fc, '-map', '0:v', '-map', '[o]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', sortie], check=True)
    return voix, musique_niv, gain


def ecart_mesure(f):
    """Même mesure sur la pub concurrente et sur notre mix : pauses (musique seule) moins trames parlées, trames de 100 ms."""
    e = niveaux(f)
    return float(np.median(e[e < np.median(e) - 8]) - np.median(e[e > np.percentile(e, 50)]))


if __name__ == '__main__':
    # ecart : un nombre en dB, ou la vidéo du concurrent (l'écart est alors mesuré dessus)
    video, musique, ref, sortie = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    debut = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
    try:
        # 20-11 : écart donné en dB = une seule passe, sans recalage. Pour une créa qui parle sans vraie pause (créas 6 et 8),
        # la mesure sur le mix prend les fins de mots pour du « fond » et le recalage ne converge pas ; on donne alors
        # écart du concurrent - 2,8 dB (correction trouvée sur la créa 2, validée par Raji, où la mesure est fiable).
        ecart = float(ref)
        voix, mn, g = ajouter(video, musique, ecart, sortie, debut)
        print(f'{sortie} : musique réglée à {g:+.1f} dB (écart posé {ecart:+.1f} dB, une passe)'); sys.exit()
    except ValueError: cible = ecart_mesure(ref)
    ecart = cible
    for passe in range(6):            # le mix change la mesure (la musique remplit les pauses) : on corrige jusqu'à 0,5 dB près
        voix, mn, g = ajouter(video, musique, ecart, sortie, debut)
        obtenu = ecart_mesure(sortie)
        print(f'passe {passe + 1} : écart obtenu {obtenu:+.1f} dB, visé {cible:+.1f} dB')
        if abs(obtenu - cible) <= 0.5: break
        ecart += cible - obtenu
    print(f'{sortie} : musique réglée à {g:+.1f} dB (écart final {obtenu:+.1f} dB, concurrent {cible:+.1f} dB)')
