import logging

#logging.basicConfig(level=logging.DEBUG) 

logging.basicConfig(
    filename="meine_logging.log", 
    filemode="w", 
    level=logging.DEBUG
    ) # Setzt das Logging-Level auf CRITICAL, um nur kritische Meldungen anzuzeigen

#Bsp. 1

"""logging.debug("Dies ist eine Debug-Nachricht")
logging.info("Dies ist eine Info-Nachricht")
logging.warning("Dies ist eine Warnung")
logging.error("Dies ist eine Fehlermeldung")
logging.critical("Dies ist eine kritische Fehlermeldung")
"""

logging.debug("Programm gestartet")
logging.info("Alles läuft gut")
logging.warning("Achtung, etwas stimmt nicht!")
logging.error("Ein Fehler ist aufgetreten")
