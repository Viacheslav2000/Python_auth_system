# Python_auth_system
Ein konsolenbasiertes System zur Benutzerregistrierung und -anmeldung in Python mit JSON-Datenspeicherung und Passwort-Hashing über PBKDF2-HMAC-SHA256 inklusive individuellem Salt.
Funktionen

• Benutzerregistrierung (register_user):

• Validierung von Vor- und Nachname (nur Buchstaben erlaubt)

• Altersprüfung (numerische Eingabe, Mindestalter 18 Jahre)

• Prüfung des Benutzernamens: Länge von 3 bis 15 Zeichen, keine Duplikate vorhanden, keine Sonderzeichen außer Punkt (.) und Unterstrich (_)

• Passwort-Validierung: mindestens 8 Zeichen, nicht leer, darf weder Vorname, Nachname noch Benutzername enthalten, muss mindestens einen Großbuchstaben sowie sowohl Buchstaben als auch Ziffern enthalten, keine Sonderzeichen außer . und _

• Generierung eines zufälligen Salts (secrets.token_hex) und Hashing des Passworts mit hashlib.pbkdf2_hmac(«sha256», ...)

• Anmeldung (login_user):

• Suche des Benutzers anhand des Logins

• Überprüfung des eingegebenen Passworts mit dem gespeicherten Salt

• Wiederholte Eingabemöglichkeit bei fehlerhaften Zugangsdaten

• Datenspeicherung (load_users, save_users):

• Laden und Speichern der Benutzerdaten im UTF-8-kodierten JSON-Format

Datenstruktur

Beim Ausführen des Programms werden die Benutzerdaten als JSON-Dictionary gespeichert, wobei der Login als Schlüssel dient:

{
«beispiel_user»: {
«name»: «max»,
«sur_name»: «mustermann»,
«age»: 22,
«salt»: «hex_salt_string»,
«hash»: «hex_hash_string»
}
}
