# News Intelligence – Segmentering av nyhetsläsare

Individuell uppgift inom statistisk programmering och maskininlärning, BI-analytikerprogrammet på Nackademin.

## Affärsproblem

Digitala nyhetssajter bygger traditionellt på en gemensam redaktionell innehållsprioritering, samtidigt som läsarna har olika intressen, läsvanor och engagemangsnivåer.

Genom att identifiera och förstå olika läsarsegment kan nyhetsföretag skapa förutsättningar för en mer relevant och personaliserad läsupplevelse, utan att göra avkall på den redaktionella nyhetsvärderingen.

En bättre förståelse för läsarnas beteenden kan även bidra till mer träffsäkra strategier för att öka engagemanget, attrahera nya prenumeranter och behålla befintliga prenumeranter.

## Frågeställningar

- Går det att identifiera tydliga grupper av nyhetsläsare utifrån deras läsbeteenden och intressen?
- Vilka egenskaper skiljer de identifierade grupperna åt?
- Finns det skillnader i prenumerationsgrad mellan grupperna?

## Dataset

Projektet använder EB-NeRD (Ekstra Bladet News Recommendation Dataset), ett dataset baserat på verkliga läsbeteenden från den danska nyhetssajten Ekstra Bladet.

Analysen utgår från Large-versionen av datasetet och omfattar 13 638 läsare med tillgänglig information om både ålder och kön.

Datasetet innehåller bland annat:

- Artikelklick och lästid
- Sessioner och besökstidpunkter
- Artikelkategorier
- Demografiska uppgifter
- Prenumerationsstatus

Datakälla: [EB-NeRD Benchmark](https://github.com/ebanalyse/ebnerd-benchmark)

## Metod

Projektet genomförs i följande steg:

1. Datainläsning och datakvalitetskontroll
2. Explorativ dataanalys (EDA)
3. Feature engineering
4. Feature selection
5. Preprocessing
6. Baseline-modell med K-means
7. Modellförbättring genom utökade modellvariabler
8. Klusterprofilering och statistiska tester
9. Affärsrekommendationer och slutsatser
10. Implementering i Streamlit

### Baseline-modell

Den första modellen använder fyra variabler som beskriver läsarnas engagemang:

- Totalt antal klick
- Genomsnittlig lästid
- Klick per session
- Antal aktiva dagar

### Utökad modell

Den utökade modellen kombinerar engagemangsvariablerna med fem variabler som beskriver andelen klick inom olika innehållskategorier:

- Nyheter
- Sport
- Underhållning
- Kriminalnyheter
- Övrigt

Modellerna utvärderas med Inertia, Silhouette Score och Davies-Bouldin Index samt klustrens storlek och affärsmässiga relevans.

Demografiska variabler, prenumerationsstatus och lästidpunkter används för profilering av segmenten, inte som input till klustringsmodellerna.

## Resultat

Baseline-modellen identifierar två huvudsakliga grupper baserade på engagemang. Genom att inkludera innehållspreferenser identifierar den utökade modellen sex mer nyanserade läsarsegment.

| Läsarsegment | Antal läsare | Andel | Prenumerationsgrad |
|---|---:|---:|---:|
| Övrigt | 941 | 6,9 % | 33,3 % |
| Nyheter | 1 545 | 11,3 % | 27,8 % |
| Sport | 2 106 | 15,4 % | 40,6 % |
| Underhållning | 1 126 | 8,3 % | 34,3 % |
| Kriminalnyheter | 882 | 6,5 % | 42,5 % |
| Högaktiva | 7 038 | 51,6 % | 63,4 % |
| **Totalt** | **13 638** | **100 %** | **50,0 %** |

Den utökade modellen ger en mer nyanserad bild av läsarnas beteenden och intressen. Trots en lägre Silhouette Score bedöms modellen vara mer relevant för projektets affärsproblem. Eftersom modellerna använder olika uppsättningar av variabler bör utvärderingsmåtten inte jämföras direkt utan hänsyn till modellernas olika syften.

Statistiska tester visar signifikanta samband mellan segmenttillhörighet och ålder, kön samt prenumerationsstatus. Prenumerationsstatus uppvisar det starkaste sambandet av de tre undersökta variablerna.

## Affärsnytta

De identifierade läsarsegmenten kan användas som underlag för mer relevanta innehållsrekommendationer, segmentanpassade prenumerationserbjudanden och strategier för ökat engagemang och lojalitet.

| Läsarsegment | Affärsrekommendation |
|---|---|
| Övrigt | Undersöka vilka underkategorier som driver läsarnas intresse. |
| Nyheter | Testa riktade prenumerationserbjudanden. |
| Sport | Stärka återkommande besök genom sportbevakning och liverapportering. |
| Underhållning | Testa relaterade artiklar och innehållsrekommendationer för att öka engagemanget. |
| Kriminalnyheter | Erbjuda uppföljningar och fördjupningar inom kriminaljournalistik. |
| Högaktiva | Prioritera lojalitet, prenumerationsvärde och åtgärder för att behålla engagerade läsare. |

Rekommendationerna är hypoteser baserade på analysens resultat och bör utvärderas genom exempelvis A/B-testning innan de implementeras i verksamheten.

## Streamlit-applikation

Projektet innehåller en interaktiv Streamlit-applikation som demonstrerar hur den tränade K-means-modellen kan användas i praktiken.

Applikationen återanvänder den tränade modellen och samma förbehandling som används i notebooken.

### Befintlig läsare

Användaren kan välja ett användar-ID och få information om:

- Segmenttillhörighet
- Läsarens engagemang
- Innehållspreferenser
- Segmentets storlek och prenumerationsgrad
- Affärsrekommendationer

### Simulera läsare

Användaren kan skapa en hypotetisk läsarprofil genom att justera engagemangsvariabler och innehållsintressen. Modellen klassificerar därefter läsaren i ett av de sex segmenten.

Applikationen demonstrerar därmed hur modellen kan användas för att klassificera läsare och skapa underlag för affärsbeslut.

## Projektstruktur

```text
News_Intelligence/
├── artifacts/
│   ├── cluster_profiles.csv
│   ├── profile_index.csv
│   ├── reader_model.joblib
│   └── readers.parquet
├── LARGE/
│   ├── train/
│   │   ├── behaviors.parquet
│   │   └── history.parquet
│   └── articles.parquet
├── app.py
├── Nyhetsanalys.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

Projektstrukturen visar hur projektet ser ut lokalt efter att datasetet har laddats ner och notebooken har körts. Rådata, individuella läsardata och lokala säkerhetskopior inkluderas inte i GitHub-repositoryt.

### Beskrivning av projektfiler

| Fil eller mapp | Beskrivning |
|---|---|
| `Nyhetsanalys.ipynb` | Fullständig dataanalys, modellträning, utvärdering och slutsatser. |
| `app.py` | Interaktiv Streamlit-applikation. |
| `artifacts/` | Exporterad modell, förbehandling, läsardata och segmentprofiler. |
| `cluster_profiles.csv` | Sammanställda egenskaper för respektive läsarsegment. |
| `profile_index.csv` | Segmentens profilindex i förhållande till hela analysurvalet. |
| `reader_model.joblib` | Tränad K-means-modell och tillhörande förbehandling. |
| `readers.parquet` | Bearbetade läsardata med segmenttillhörighet. |
| `LARGE/` | Rådata från EB-NeRD Large. |
| `requirements.txt` | Pythonbibliotek som krävs för att köra projektet. |
| `.gitignore` | Filer och mappar som undantas från versionshantering. |
| `README.md` | Projektdokumentation och installationsinstruktioner. |

## Installation och användning

### 1. Installera Pythonbibliotek

Projektet har utvecklats med Python 3.14.6.

Öppna en terminal i projektmappen.

**Windows:**

```bash
python -m pip install -r requirements.txt
```

**macOS:**

```bash
python3 -m pip install -r requirements.txt
```

Samtliga bibliotek som behövs för notebooken och Streamlit-applikationen finns angivna i requirements.txt.
### 2. Hämta datasetet

Ladda ner EB-NeRD Large från datasetets officiella webbplats:

https://recsys.eb.dk/

Packa upp datasetet och placera filerna enligt följande struktur:

```text
LARGE/
├── train/
│   ├── behaviors.parquet
│   └── history.parquet
└── articles.parquet
```

Rådata inkluderas inte i GitHub-repositoryt på grund av datasetets storlek.

### 3. Kör notebooken

Öppna `Nyhetsanalys.ipynb` i VS Code eller Jupyter Notebook.

Starta om kerneln och kör samtliga celler i ordning.

Notebooken genomför analysen, tränar modellerna och exporterar de filer som behövs för Streamlit-applikationen till mappen `artifacts`.

### 4. Starta Streamlit-applikationen

Notebooken behöver köras innan applikationen startas första gången, eftersom den genererar de modell- och datafiler som applikationen behöver.

Öppna en terminal i projektmappen.

**Windows:**

```bash
python -m streamlit run app.py
```

**macOS:**

```bash
python3 -m streamlit run app.py
```

Applikationen öppnas automatiskt i webbläsaren.

Om webbläsaren inte öppnas automatiskt, gå till:

http://localhost:8501

Av licensskäl inkluderas inte individuella läsardata i GitHub-repositoryt. Filen readers.parquet genereras lokalt när notebooken körs.

Om de exporterade modell- och datafilerna redan finns tillgängliga i mappen `artifacts` kan applikationen startas utan att hela notebooken körs om.

## Verktyg och tekniker

| Verktyg | Användningsområde |
|---|---|
| Python | Programmering och dataanalys |
| DuckDB | Datainläsning och bearbetning av parquetfiler |
| Pandas och NumPy | Databearbetning och feature engineering |
| Scikit-learn | Preprocessing, klustring och modellutvärdering |
| SciPy och Statsmodels | Statistiska tester |
| Matplotlib och Seaborn | Visualisering och explorativ dataanalys |
| Plotly | Interaktiva visualiseringar i applikationen |
| Streamlit | Implementering av interaktiv applikation |
| Joblib | Export och återanvändning av tränad modell |
| PyArrow | Hantering av parquetfiler |
| Jupyter Notebook | Dokumentation och genomförande av analys |
| Git och GitHub | Versionshantering |

## Begränsningar

- Analysen omfattar endast läsare med tillgänglig information om både ålder och kön. Detta motsvarar cirka 1,73 % av användarna i det ursprungliga urvalet och kan påverka resultatens representativitet.
- Datasetet omfattar en begränsad observationsperiod, vilket innebär att långsiktiga förändringar i läsbeteenden inte undersöks.
- Klustren uppvisar överlappning och ska därför inte betraktas som helt separerade läsargrupper.
- Mindre artikelkategorier har grupperats under Övrigt, vilket innebär att vissa innehållsintressen inte analyseras separat.
- Identifierade statistiska samband innebär inte att det finns ett orsakssamband mellan segmenttillhörighet och prenumerationsstatus.

## Möjliga förbättringar

- Utöka analysen till en större andel av läsarpopulationen.
- Undersöka läsarbeteenden över en längre tidsperiod.
- Utvärdera segmentens stabilitet över tid.
- Analysera innehållspreferenser på en mer detaljerad kategorinivå.
- Utvärdera affärsrekommendationerna genom A/B-testning.

## Slutsats

Projektet visar hur maskininlärning kan användas för att identifiera och förstå olika grupper av nyhetsläsare.

Genom att kombinera engagemangsvariabler med innehållspreferenser skapas mer nyanserade läsarsegment som kan bidra till en bättre förståelse för läsarnas beteenden, intressen och prenumerationsstatus.

Streamlit-applikationen demonstrerar hur den tränade modellen kan användas i praktiken som ett beslutsstöd för ett nyhetsföretag.