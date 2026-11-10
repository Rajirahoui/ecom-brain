import CoreGraphics
let l = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]]
for w in l where (w["kCGWindowOwnerName"] as? String) == CommandLine.arguments[1] && (w["kCGWindowLayer"] as? Int) == 0 {
  let b = w["kCGWindowBounds"] as! [String: Any]
  if (b["Height"] as! Double) > 300 { print(w["kCGWindowNumber"]!, b["Width"]!, b["Height"]!) }
}
