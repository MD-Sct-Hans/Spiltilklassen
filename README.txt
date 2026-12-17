KLASSESPIL - GRATIS SPILPORTAL (TESTVERSION)
========================================

LOKALT:
1. Pak zip-filen ud.
2. Start en lokal webserver i den udpakkede mappe, fx: python -m http.server 8000
3. Åbn http://localhost:8000 og klik 'Spil nu'.
4. Brug 'Download', når knappen vises for et selvstændigt HTML-spil.

SPILOVERSIGTEN:
- Forsidens spil, billeder, fag og klassetrin står i klassespil-katalog.json.
- Når et spil tilføjes, flyttes eller omdøbes, opdatér kataloget i samme commit.
- Stier er relative til forsiden. Skriv klasser som tal fra 0 til 9 og fag som en liste.
- Brug gradeScope: "all" for alle klassetrin eller "independent" for klassetrinsuafhængige værktøjer.
- Forsiden henter oversigten fra samme adresse som siden, ikke fra GitHubs API.

UDGIV GRATIS VIA GITHUB PAGES:
1. Opret en konto på github.com, hvis du ikke allerede har en.
2. Opret et nyt PUBLIC repository, fx klassespil.
3. Upload alle filer og mapper fra denne zip til roden af repository.
   Behold mappestrukturen assets/ og spil/.
4. Under Settings > Pages, vælg Deploy from a branch, main og /(root).
5. Gem. GitHub viser herefter den offentlige adresse.

UDGIV VIA CLOUDFLARE PAGES:
1. Opret en Cloudflare-konto.
2. Under Workers & Pages, opret et Pages-projekt med Direct Upload.
3. Upload den udpakkede mappe.
4. Cloudflare giver en offentlig .pages.dev-adresse.

VIGTIGT:
- Navnet 'KlasseSpil' er kun et foreløbigt arbejdsnavn. Undersøg om navnet kan bruges før offentlig lancering.
- Denne udgave bruger ingen tredjepartsbiblioteker eller sporing.
- Hostingudbydere kan dog føre serverlogs og behandle IP-adresser.
- Husk korrekt beskrivelse af privatliv og kontaktoplysninger før lancering.
- Afprøv især grafiske koordinater og svarknapper på smartboard.
- Alle filerne må ændres og tilpasses efter behov.
