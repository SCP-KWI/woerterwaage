# Wörter-Waage

Statische Web-App für KI-Lektion 14 (Bias), gestaltet nach dem Vorbild des TensorFlow Embedding Projectors:
Zwei Wörter bilden die Endpunkte links und rechts (Standard: man / woman, änderbar). Wörter in der Mitte rutschen zu dem
Endpunkt, dem sie näher sind; rechts steht eine Tabelle mit beiden Abständen. Die Punktwolke zeigt alle 10'000 Wörter
(links–rechts = Waage, Höhe = erste Hauptkomponente, nur zum Verteilen). Punkt anklicken = Wort hinzufügen.
Rechnet genau wie der TensorFlow Embedding Projector mit «Sphereize data» (Vektoren zentriert und auf Länge 1 gebracht).

- `index.html` – die ganze App (HTML, CSS, JS, keine Abhängigkeiten, kein Server-Code, keine Daten der Nutzer:innen)
- `data/woerter.txt` – 10'000 Wörter, eines pro Zeile
- `data/vektoren.bin` – 10'000 × 200 Werte, Int16 little-endian, zentriert und normiert, ×32767
- `daten_erzeugen.py` – erzeugt die beiden Datendateien aus dem Original

Daten: «Word2Vec 10K» aus dem TensorFlow Embedding Projector
(github.com/tensorflow/embedding-projector-standalone, oss_data/word2vec_10000_200d_*; Apache License 2.0).

## Betrieb (static tier)

`docker-compose.yml` mit `nginx:alpine`, Ordner `/opt/phisch_apps/woerterwaage/`, Subdomain `woerterwaage.schaffner.xyz`.

1. Ordner auf den Server kopieren: `/opt/phisch_apps/woerterwaage/`, dann `docker compose up -d`
2. Hostpoint: CNAME `woerterwaage.schaffner.xyz → schaffnerxyz.duckdns.org`, ~5 Min. warten (`nslookup woerterwaage.schaffner.xyz`)
3. NPM: Proxy Host `woerterwaage.schaffner.xyz` → `woerterwaage`, Port 80, **ohne SSL** speichern → prüfen, ob in
   `/home/pip/docker/npm/data/nginx/proxy_host/` eine neue `.conf` liegt → dann SSL (Let's Encrypt) hinzufügen
4. Dashboard: Inhalt von `app.json` in `/opt/phisch_apps/dashboard/apps.json` eintragen,
   `cd /opt/phisch_apps/dashboard && docker compose restart`
5. Im Inkognito-Fenster testen: «captain» → Abstand zu man 0.725, zu woman 0.846, näher bei «man»
