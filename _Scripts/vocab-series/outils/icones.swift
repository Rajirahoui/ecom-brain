// Dessine l'icône de l'extension : carré arrondi orange, « V » blanc. Usage : swift icones.swift <dossier>
import AppKit

let dossier = CommandLine.arguments[1]
for taille in [16, 48, 128] {
    let s = CGFloat(taille)
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: taille, pixelsHigh: taille, bitsPerSample: 8,
                               samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB,
                               bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
    NSColor(red: 0.96, green: 0.46, blue: 0.13, alpha: 1).setFill()
    NSBezierPath(roundedRect: NSRect(x: 0, y: 0, width: s, height: s), xRadius: s * 0.22, yRadius: s * 0.22).fill()
    let attributs: [NSAttributedString.Key: Any] = [.font: NSFont.boldSystemFont(ofSize: s * 0.72), .foregroundColor: NSColor.white]
    let v = NSAttributedString(string: "V", attributes: attributs)
    let t = v.size()
    v.draw(at: NSPoint(x: (s - t.width) / 2, y: (s - t.height) / 2))
    NSGraphicsContext.restoreGraphicsState()
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(dossier)/\(taille).png"))
}
