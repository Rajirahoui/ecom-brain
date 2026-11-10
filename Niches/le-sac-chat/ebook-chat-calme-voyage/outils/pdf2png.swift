import Foundation
import PDFKit
import AppKit
// usage: pdf2png <in.pdf> <outdir> [scale]
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let out = a[2]; let sc = a.count > 3 ? Double(a[3])! : 1.5
for i in 0..<doc.pageCount {
  let p = doc.page(at: i)!; let r = p.bounds(for: .mediaBox)
  let w = Int(r.width*sc), h = Int(r.height*sc)
  let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
  NSGraphicsContext.saveGraphicsState()
  let ctx = NSGraphicsContext(bitmapImageRep: rep)!; NSGraphicsContext.current = ctx
  NSColor.white.setFill(); NSRect(x:0,y:0,width:w,height:h).fill()
  ctx.cgContext.scaleBy(x: sc, y: sc); p.draw(with: .mediaBox, to: ctx.cgContext)
  NSGraphicsContext.restoreGraphicsState()
  try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: String(format: "%@/p%02d.png", out, i+1)))
}
print("pages:", doc.pageCount)
