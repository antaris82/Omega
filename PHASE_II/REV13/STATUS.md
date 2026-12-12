# Rev13 – historischer Kernelbeleg

Alle 16 öffentlich abgefragten Sätze wurden laut Brotkasten und Claude gegen Rev12 erfolgreich geprüft (Lean 4.35.0, alle propext und Quot.sound). `G733GreenPrimitiveDifference.lean.txt` ist die unveränderte geprüfte Datei; `kernel.log` enthält die aus der Nutzer-Terminalausgabe wiederhergestellten Zeilen mit exakt bestätigtem SHA-256. Der ursprüngliche Testweg ist als `check_kernel.sh.txt` archiviert; keine erneute Ausführung erforderlich.

In Rev14 wurde derselbe mathematische Beweiskörper in die produktive Bibliothek übernommen, ohne Modulkopf (Legacy-Import G732). Die Axiomabfragen liegen jetzt im gemeinsamen gezielten Audit. Status siehe Registry; die produktive Integration ist erst nach grünem Hostlauf bestätigt.
