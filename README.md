# E-handelsanalys – individuell inlämning

## Om projektet
Det här projektet är en individuell analys av försäljningsdata från en e-handelsplattform. Syftet är att ta fram ett kort beslutsunderlag inför en kommande kampanjperiod.

Jag undersöker bland annat total intäkt, antal sålda enheter, genomsnittligt ordervärde (AOV), försäljning per kategori och stad samt hur intäkterna förändras mellan månaderna.

## Projektstruktur
```text
ecommerce-analysis/
├── data/
│   └── ecommerce_sales.csv
├── notebooks/
│   └── report.ipynb
├── src/
│   ├── __init__.py
│   ├── ecommerce.py
│   ├── io_utils.py
│   ├── metrics.py
│   └── viz.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Kom igång i VS Code

1. Öppna hela projektmappen i VS Code.
2. Kontrollera att tilläggen **Python** och **Jupyter** från Microsoft är installerade.
3. Öppna terminalen i VS Code.
4. Skapa en virtuell miljö:

   ```bash
   python -m venv .venv
   ```

5. Aktivera miljön.

   **Windows PowerShell**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   source .venv/bin/activate
   ```

6. Installera beroendena:

   ```bash
   python -m pip install -r requirements.txt
   ```

7. Öppna `notebooks/report.ipynb`, välj Python-kärnan från projektets `.venv` och välj **Run All**.

## Vad rapporten innehåller
- Total intäkt och totalt antal sålda enheter
- Antal order och genomsnittligt ordervärde (AOV)
- Intäkt per produktkategori
- Intäkt per stad
- De tre kategorier som har högst intäkt
- Försäljning per månad
- Två diagram: intäkt per kategori och försäljning över tid
- Slutsatser och rekommendationer baserade på resultaten

## Kodens uppdelning
- `io_utils.py` läser in CSV-filen och kontrollerar att nödvändiga kolumner finns.
- `metrics.py` innehåller funktioner för nyckeltal och summeringar.
- `viz.py` innehåller funktioner som skapar diagram.
- `ecommerce.py` samlar flera analysfunktioner i klassen `EcommerceAnalyzer`.
- `report.ipynb` kör analysen och presenterar resultaten.

## Individuellt genomförande
Arbetet genomförs individuellt. Jag ansvarar själv för datainläsning, analys, Python-funktioner, visualiseringar, rapport, dokumentation och versionshantering.

## Versionshantering i GitHub
Jag använder Git för att spara arbetets utveckling. För att visa ett arbetsflöde med branch och Pull Request kan jag till exempel skapa en separat branch för rapporten, göra ändringar där och sedan öppna en Pull Request mot `main`. Även om jag arbetar själv kan jag granska ändringarna innan jag mergar dem.

Exempel på kommandon:

```bash
git init
git add .
git commit -m "Lägg till grundstruktur och data"
git branch feature/report
git switch feature/report
git add .
git commit -m "Skapa analysrapport och visualiseringar"
git push -u origin feature/report
```

Skapa därefter en Pull Request på GitHub från `feature/report` till `main`. Lägg inte till `.venv` i repot; den mappen ignoreras av `.gitignore`.

## Miljö
Projektet är förberett för Python 3.11. Installera paketen med `python -m pip install -r requirements.txt`.

## Begränsningar
Analysen beskriver intäkter, inte vinst. Datasetet innehåller inte kostnader, marginaler, lagerstatus eller marknadsföringskostnader. Rekommendationerna ska därför ses som ett första beslutsunderlag och inte som färdiga lönsamhetsbedömningar.

## Project setup

The project is organized into separate folders for data, source code and notebooks.

- `data/` contains the sales dataset.
- `src/` contains Python functions for the analysis.
- `notebooks/` contains the Jupyter notebook.