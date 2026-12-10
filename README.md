# NEØN · Lumen City (TEST)

Quelle der Wahrheit für die Webseite. Ablauf: Änderung hier → Test-Vorschau prüfen → Freigabe → nach Prod (neon-lumen.github.io).

Profilbilder: Jede Akte nimmt das Bild, das im NeØn-Archiv auf der Charakterseite als Profilbild gesetzt ist (Archiv-DB `chars/<id>.avatar`).
Zuordnung Archiv-ID → Datei: ruby → img/ruby.jpg · cop → img/sloane.jpg · maddie → img/maddie.jpg · aurelia → img/aurelia.jpg · selene → img/selene.jpg · iris → img/iris.jpg (erst ab Release).

## Inhalte aktualisieren
1. Michael pflegt alles im NEØN Archiv auf der Seite "Webseite" (Figuren, Story, Orte, Beziehungen, Karte, Support & Texte) und setzt Profilbilder in der Galerie.
2. Claude zieht die Daten aus der Archiv-Datenbank nach `build/dump/` (web_chars, web_locs, web_rels, web_settings, city_pins, city_districts, avatars/<archiv-id>.*).
3. `python3 build/build_content.py` erzeugt `content.json` und `img/<slug>.jpg`.
4. Push auf test → Freigabe → Promote nach Prod.
Gesperrte Figuren (lock) bekommen in content.json keinen Namen, kein Bild und keinen Pin.
