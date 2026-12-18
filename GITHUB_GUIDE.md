# GitHub – arbetsflöde när du arbetar själv

1. Skapa ett nytt, tomt repository på GitHub.
2. Öppna projektmappen i VS Code och terminalen.
3. Kör `git init`.
4. Kör `git add .` och `git commit -m "Första versionen av projektet"`.
5. Koppla repot med GitHub enligt kommandona GitHub visar, vanligtvis `git remote add origin ...`.
6. Skapa en arbetsbranch med `git switch -c feature/analysis`.
7. Gör och spara ändringar. Kör notebooken igen och kontrollera resultatet.
8. Kör `git add .`, `git commit -m "Färdigställ analysen"` och `git push -u origin feature/analysis`.
9. Öppna GitHub och skapa en Pull Request från `feature/analysis` till `main`.
10. Läs igenom ändringarna och merga Pull Requesten.

Använd ditt riktiga GitHub-repository och kontrollera att det är publikt om läraren kräver det. Lägg aldrig upp lösenord, tokens eller `.venv`.
