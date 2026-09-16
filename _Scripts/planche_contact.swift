// planche_contact.swift — assemble les images d'un dossier en une seule planche.
//
// Pourquoi : le gate HALAL impose de REGARDER chaque visuel avant publication
// (aucune femme, aucun visage d'homme visible). Sept produits x six photos = 42
// lectures. Une planche par produit ramene ca a sept, sans rien sauter.
//
// Usage : swift _Scripts/planche_contact.swift <dossier> <sortie.png> [colonnes] [vignette]

import Foundation
import AppKit

let a = CommandLine.arguments
guard a.count >= 3 else { print("usage: planche_contact.swift <dossier> <sortie.png> [colonnes] [vignette]"); exit(1) }
let dossier = URL(fileURLWithPath: a[1])
let sortie = URL(fileURLWithPath: a[2])
let colonnes = a.count >= 4 ? Int(a[3]) ?? 3 : 3
let cote = a.count >= 5 ? Int(a[4]) ?? 400 : 400

let fm = FileManager.default
var fichiers: [URL] = []
if let liste = try? fm.contentsOfDirectory(at: dossier, includingPropertiesForKeys: nil) {
    fichiers = liste.filter { ["jpg","jpeg","png","webp"].contains($0.pathExtension.lowercased()) }
                    .sorted { $0.lastPathComponent < $1.lastPathComponent }
}
guard !fichiers.isEmpty else { print("aucune image dans \(dossier.path)"); exit(1) }

let lignes = Int(ceil(Double(fichiers.count) / Double(colonnes)))
let bandeau = 26
let largeur = colonnes * cote
let hauteur = lignes * (cote + bandeau)

let img = NSImage(size: NSSize(width: largeur, height: hauteur))
img.lockFocus()
NSColor.white.setFill()
NSRect(x: 0, y: 0, width: largeur, height: hauteur).fill()

let attrs: [NSAttributedString.Key: Any] = [
    .font: NSFont.systemFont(ofSize: 15, weight: .medium),
    .foregroundColor: NSColor.black
]

for (i, f) in fichiers.enumerated() {
    guard let src = NSImage(contentsOf: f) else { continue }
    let col = i % colonnes, lig = i / colonnes
    let x = col * cote
    // AppKit a son origine en bas a gauche : on inverse pour lire de haut en bas.
    let y = hauteur - (lig + 1) * (cote + bandeau)
    src.draw(in: NSRect(x: x, y: y + bandeau, width: cote, height: cote),
             from: .zero, operation: .copy, fraction: 1.0)
    (f.lastPathComponent as NSString).draw(at: NSPoint(x: x + 6, y: y + 5), withAttributes: attrs)
}
img.unlockFocus()

guard let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff),
      let png = rep.representation(using: .png, properties: [:]) else { exit(1) }
try png.write(to: sortie)
print("\(fichiers.count) image(s) → \(sortie.path)")
