
import sys
import os
from ui import run # Importiere und führe die Funktion 'run' aus dem Modul 'ui' innerhalb von 'app' aus

# Füge das Verzeichnis 'app' zum Systempfad hinzu, um Module daraus importieren zu können
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

# Starte die Anwendung durch Ausführen der Funktion 'run'
app = run()

