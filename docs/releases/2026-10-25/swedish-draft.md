# Svenskt presentationsutkast — lokal releasekandidat

Datum: 2026-10-25. Utkast för Project Maintainers faktagranskning, inte en inskickad tävlingstext.
Personliga erfarenheter och påståenden om tidigare kunskaper måste skrivas eller
bekräftas av deltagaren. Texten ersätter inte den personliga dagboken.

## Från prestandasiffra till ett begripligt experiment

Projektet undersöker hur en dator klarar avgränsade beräknings- och ML-arbetsuppgifter.
Målet är att kunna se vad som kördes, hur lång tid det tog, vilken kvalitet resultatet
hade och vilka begränsningar som finns i jämförelsen.

Verktyget körs lokalt. Den nuvarande grunden består av ett litet NumPy-test,
random-forest-experiment och ett separat syntetiskt CNN-experiment på CPU.
Resultaten sparas så att rapporter kan öppnas och återskapas utan att träningen körs igen.
Det finns både kommandon och en Windows-förhandsversion med grafiskt gränssnitt.

AI har använts som stöd för undersökning, planering, implementation, dokumentation och
verifiering. I den här releasekontrollen användes AI-assistenten för att köra befintliga
tester, kontrollera installation i nya miljöer och sammanställa spårbar evidens.
En viktig del av arbetet är att skilja förslag och antaganden från faktiskt testad funktion.

En dokumenterad lärdom från CNN-arbetet var att snabb genomförd träning inte räcker:
den första träningsinställningen missade kvalitetskravet i vissa försök. Receptet ändrades
därför genom separat utvecklingsdata innan en ny utvärdering gjordes. Äldre misslyckanden
har bevarats. Under releasekontrollen upptäcktes också att det äldre programpaketets
källkodshashar inte helt matchade den aktuella källkoden; därför byggdes en ny kandidat. Den synliga granskningen hittade dessutom felkodade etiketter och klippta knappar i CNN-fönstret. Båda visningsfelen rättades och den korrigerade versionen byggdes och kontrollerades på nytt.

Testerna är avgränsade. Syntetisk träffsäkerhet visar inte automatiskt kvalitet på verkliga
problem, och NumPy-testet är inte ett generellt betyg på datorn. Den verifierade miljön
är en Windows ARM64-utvecklingsdator med AMD64-körmiljö. GPU, NPU, andra operativsystem
och en separat ren dator har inte verifierats i denna releasekontroll.

Nästa utvecklingssteg är att knyta forskningsunderlaget tydligare till projektets
kontrakt och uppgifter. Därefter kan kontrollerade experiment bättre förklara vilka
flaskhalsar som faktiskt påverkar ett resultat.

## Deltagarens återstående komplettering

- Beskriv med egna ord vad som tidigare var svårt eller inte gick att genomföra.
- Bekräfta vilka delar av AI-arbetet och projektets utveckling du själv kan förklara.
- Lägg till verifierbara användningsuppgifter; tokenmängd och kostnad är okända här.
- Granska text, bild, rättigheter, integritet och aktuella formulärkrav före inskickning.
- Bekräfta synlig gränssnittsanvändning och eventuella kvarvarande problem i releasechecklistan.

Bildförslag: `cpu-reproduction.png`, en egenproducerad tabell från sparade mätvärden.
Den är inte en skärmbild av programmets gränssnitt. Ingen publicering är gjord.
