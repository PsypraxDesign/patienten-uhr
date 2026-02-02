"""
Patienten-Uhr Server
====================

Startet einen lokalen Webserver für die Patienten-Uhr.

Nutzung:
    python server.py

Die Uhr ist dann erreichbar unter:
    - Lokal: http://localhost:XXXX
    - Im Netzwerk: http://[DEINE-IP]:XXXX

Auf dem Tablet im Browser diese Adresse öffnen.
Drücke Strg+C zum Beenden.
"""

import http.server
import socketserver
import socket
import webbrowser
import os
import sys

# Liste von Ports die probiert werden
PORTS_TO_TRY = [8080, 8888, 5000, 5500, 3000, 9000, 8000]

def get_local_ip():
    """Ermittelt die lokale IP-Adresse im Netzwerk."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"

def find_free_port():
    """Findet einen freien Port aus der Liste."""
    for port in PORTS_TO_TRY:
        try:
            # Teste ob der Port frei ist
            test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            test_socket.settimeout(1)
            result = test_socket.connect_ex(('127.0.0.1', port))
            test_socket.close()
            
            if result != 0:  # Port ist frei
                return port
        except Exception:
            continue
    
    # Falls alle Ports belegt sind, lass das System einen finden
    return 0

def main():
    # Wechsle ins Verzeichnis des Scripts
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Prüfe ob index.html existiert
    if not os.path.exists("index.html"):
        print("❌ Fehler: index.html nicht gefunden!")
        print(f"   Aktuelles Verzeichnis: {os.getcwd()}")
        input("Drücke Enter zum Beenden...")
        sys.exit(1)
    
    # Finde freien Port
    port = find_free_port()
    
    # Server-Handler (ohne Log-Spam)
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass  # Keine Log-Ausgaben
    
    # Server erstellen mit SO_REUSEADDR
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        httpd = socketserver.TCPServer(("0.0.0.0", port), QuietHandler)
    except OSError as e:
        print(f"❌ Fehler beim Starten des Servers: {e}")
        print()
        print("   Mögliche Lösungen:")
        print("   1. Andere Anwendung beenden, die den Port nutzt")
        print("   2. Windows-Firewall prüfen")
        print("   3. Als Administrator ausführen")
        print()
        input("Drücke Enter zum Beenden...")
        sys.exit(1)
    
    # Tatsächlich verwendeten Port ermitteln
    actual_port = httpd.server_address[1]
    local_ip = get_local_ip()
    
    print()
    print("=" * 55)
    print("  🕐  PATIENTEN-UHR GESTARTET")
    print("=" * 55)
    print()
    print("  Adressen:")
    print(f"    • Lokal:    http://localhost:{actual_port}")
    print(f"    • Netzwerk: http://{local_ip}:{actual_port}")
    print()
    print("  Für Tablet/Monitor:")
    print(f"    Öffne im Browser: http://{local_ip}:{actual_port}")
    print()
    print("  Tastenkürzel in der Uhr:")
    print("    • Leertaste = Start/Pause")
    print("    • R = Zurücksetzen")
    print("    • F = Vollbild")
    print()
    print("  Drücke Strg+C zum Beenden")
    print("=" * 55)
    print()
    
    # Browser automatisch öffnen
    try:
        webbrowser.open(f"http://localhost:{actual_port}")
    except Exception:
        pass
    
    # Server starten
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Server beendet.")
    finally:
        httpd.server_close()

if __name__ == "__main__":
    main()
