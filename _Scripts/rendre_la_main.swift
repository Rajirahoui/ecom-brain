// Cache les fenetres du robot des qu'elles passent devant Raji.
//
// Pourquoi (2026-10-02) : Chrome se met au premier plan a chaque onglet que le robot
// ouvre par CDP, meme lance avec `open -g`, meme deja cache (re-verifie le 2026-11-08).
// C'est macOS, aucun flag ne l'empeche. Ce demon ecoute les changements d'app active.
//
// 2026-11-08, ordre de Raji : « l'application ChatGPT ne doit pas apparaitre devant
// mon ecran, elle ne doit pas apparaitre tout court. Toutes les fenetres du robot ne
// doivent pas interferer avec moi. » Deux changements :
//   1. on ne se contente plus de rendre le focus : l'app du robot est CACHEE (hide).
//      Rendre le focus laissait la fenetre du robot par-dessus celles des autres apps.
//      Teste le 2026-11-08 sur un Chrome jetable cache : rendu a 60 images/s, clic
//      Playwright en 77 ms, capture d'ecran OK. Le pilotage CDP n'a pas besoin d'une
//      fenetre visible.
//   2. l'app ChatGPT est surveillee aussi : si elle passe devant sans geste de Raji,
//      elle est cachee.
//
// Robot = un Chrome lance avec --remote-debugging-port (tous les Chrome pilotes par
// CDP : robot 9444, social 9223, SEMrush, SERP...) ou portant un profil ci-dessous.
// Le Chrome de Raji (sans port de debogage) n'est jamais touche.
//
// Geste de Raji respecte : clic souris < 0,5 s (Dock, fenetre) ; pour ChatGPT seulement,
// aussi un modificateur < 0,4 s (cmd+Tab, double cmd). Il veut regarder : on laisse.
//
// Compilation : swiftc -O _Scripts/rendre_la_main.swift -o ~/.claude/lesacchat/bin/rendre-la-main
// Lance par ~/Library/LaunchAgents/com.lesacchat.rendre-la-main.plist (KeepAlive).

import AppKit
import CoreGraphics

let PROFILS_ROBOT = ["pw-robot-profile", "pw-influence-profile"]
let APPS_A_CACHER = ["com.openai.codex", "com.openai.chat"]  // l'app ChatGPT (bundle com.openai.codex)
let JOURNAL = (NSHomeDirectory() as NSString).appendingPathComponent(".claude/lesacchat/rendre-la-main.log")

func journal(_ texte: String) {
    let f = DateFormatter()
    f.dateFormat = "yyyy-MM-dd HH:mm:ss"
    let ligne = "[\(f.string(from: Date()))] \(texte)\n"
    if let h = FileHandle(forWritingAtPath: JOURNAL) {
        h.seekToEndOfFile(); h.write(ligne.data(using: .utf8)!); h.closeFile()
    } else {
        FileManager.default.createFile(atPath: JOURNAL, contents: ligne.data(using: .utf8))
    }
}

func ligneDeCommande(_ pid: pid_t) -> String {
    let p = Process()
    p.executableURL = URL(fileURLWithPath: "/bin/ps")
    p.arguments = ["-ww", "-o", "command=", "-p", String(pid)]
    let tuyau = Pipe()
    p.standardOutput = tuyau
    p.standardError = FileHandle.nullDevice
    do { try p.run() } catch { return "" }
    p.waitUntilExit()
    return String(data: tuyau.fileHandleForReading.readDataToEndOfFile(), encoding: .utf8) ?? ""
}

var cacheRobot: [pid_t: Bool] = [:]
func estChromeRobot(_ app: NSRunningApplication) -> Bool {
    guard app.bundleIdentifier == "com.google.Chrome" else { return false }
    if let r = cacheRobot[app.processIdentifier] { return r }
    let cmd = ligneDeCommande(app.processIdentifier)
    let r = cmd.contains("--remote-debugging-port") || PROFILS_ROBOT.contains { cmd.contains($0) }
    cacheRobot[app.processIdentifier] = r
    return r
}

func estACacher(_ app: NSRunningApplication) -> Bool {
    if let id = app.bundleIdentifier, APPS_A_CACHER.contains(id) { return true }
    return estChromeRobot(app)
}

func nom(_ app: NSRunningApplication) -> String {
    estChromeRobot(app) ? "Chrome robot (PID \(app.processIdentifier))" : (app.localizedName ?? "?")
}

// Le clavier ne compte que pour ChatGPT : Raji qui tape une majuscule pendant qu'un
// Chrome du robot vole le focus ressemblerait a un cmd+Tab, et le robot resterait
// devant lui. Pour voir un Chrome du robot, Raji clique son icone dans le Dock.
func gesteDeRaji(_ app: NSRunningApplication) -> Bool {
    let s = CGEventSourceStateID.combinedSessionState
    if CGEventSource.secondsSinceLastEventType(s, eventType: .leftMouseDown) < 0.5 { return true }
    if estChromeRobot(app) { return false }
    return CGEventSource.secondsSinceLastEventType(s, eventType: .flagsChanged) < 0.4
}

var precedente: NSRunningApplication? = NSWorkspace.shared.frontmostApplication

func cacher(_ app: NSRunningApplication) {
    let avant = precedente
    app.hide()
    // Cacher l'app active rend la main a l'app suivante ; on vise celle d'avant.
    if let avant = avant, !avant.isTerminated, !estACacher(avant) {
        avant.activate(options: [])
    }
    // Activation cooperative de macOS 14+ : hide() peut etre ignore une fois. On relit.
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.3) {
        if !app.isTerminated && !app.isHidden { app.hide() }
    }
}

NSWorkspace.shared.notificationCenter.addObserver(
    forName: NSWorkspace.didActivateApplicationNotification, object: nil, queue: .main
) { note in
    guard let app = note.userInfo?[NSWorkspace.applicationUserInfoKey] as? NSRunningApplication else { return }
    if !estACacher(app) {
        precedente = app
        return
    }
    if gesteDeRaji(app) {
        journal("\(nom(app)) mis devant par Raji (clic ou clavier) : on laisse")
        return
    }
    journal("\(nom(app)) a pris le focus -> cache, rendu a \(precedente?.localizedName ?? "?")")
    cacher(app)
}

NSWorkspace.shared.notificationCenter.addObserver(
    forName: NSWorkspace.didTerminateApplicationNotification, object: nil, queue: .main
) { note in
    if let app = note.userInfo?[NSWorkspace.applicationUserInfoKey] as? NSRunningApplication {
        cacheRobot.removeValue(forKey: app.processIdentifier)
    }
}

journal("demarrage v2 (cache Chrome CDP + profils \(PROFILS_ROBOT.joined(separator: ", ")) + ChatGPT)")
RunLoop.main.run()
