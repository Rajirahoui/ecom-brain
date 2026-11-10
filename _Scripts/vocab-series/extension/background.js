// Un clic sur l'icône ouvre le panneau latéral. C'est tout ce que fait le service worker.
chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true }).catch(() => {});
