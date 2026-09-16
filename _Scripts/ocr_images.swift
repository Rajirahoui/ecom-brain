// ocr_images.swift — OCR par lot, via le framework Vision d'Apple (aucune dependance,
// aucun appel reseau). Ecrit un JSON : { fichier: [lignes de texte] }.
//
// Pourquoi : les fiches AliExpress portent une partie des caracteristiques DANS
// l'image (schemas cotes, tableaux de dimensions). Les lire une par une a l'oeil
// coute cher et ne passe pas a l'echelle sur 180 images. Vision les lit toutes en
// quelques secondes ; on ne relit visuellement que celles qui portent du texte.
//
// Usage : swift _Scripts/ocr_images.swift <dossier> [sortie.json]

import Foundation
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count >= 2 else { print("usage: ocr_images.swift <dossier> [sortie.json]"); exit(1) }
let racine = URL(fileURLWithPath: args[1])
let sortie = args.count >= 3 ? args[2] : "-"

var fichiers: [URL] = []
if let e = FileManager.default.enumerator(at: racine, includingPropertiesForKeys: nil) {
    for cas in e {
        guard let u = cas as? URL else { continue }
        let ext = u.pathExtension.lowercased()
        if ["jpg","jpeg","png","webp"].contains(ext) { fichiers.append(u) }
    }
}
fichiers.sort { $0.path < $1.path }

var resultat: [String: [String]] = [:]
for f in fichiers {
    guard let img = NSImage(contentsOf: f),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let requete = VNRecognizeTextRequest()
    requete.recognitionLevel = .accurate
    // Les fiches fournisseur melangent francais, anglais et chinois.
    requete.recognitionLanguages = ["fr-FR", "en-US", "zh-Hans"]
    requete.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    do { try handler.perform([requete]) } catch { continue }
    let lignes = (requete.results ?? []).compactMap { $0.topCandidates(1).first?.string }
        .map { $0.trimmingCharacters(in: .whitespacesAndNewlines) }
        .filter { !$0.isEmpty }
    if !lignes.isEmpty {
        let rel = f.path.replacingOccurrences(of: racine.path + "/", with: "")
        resultat[rel] = lignes
    }
}

let data = try JSONSerialization.data(withJSONObject: resultat, options: [.prettyPrinted, .sortedKeys, .withoutEscapingSlashes])
if sortie == "-" { print(String(data: data, encoding: .utf8)!) }
else { try data.write(to: URL(fileURLWithPath: sortie)) ; print("\(resultat.count) image(s) avec texte sur \(fichiers.count) → \(sortie)") }
