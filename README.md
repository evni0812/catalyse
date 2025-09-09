# 🐱 Catalyse - AI Data Analyse Tool

😺 Een krachtige Streamlit applicatie die CSV en Excel bestanden analyseert met behulp van OpenAI's GPT-5-nano model. Perfect voor het samenvatten van categoriale data in een gestructureerde omgeving zoals Snowflake.

Catalyse is jouw AI-powered assistent die complexe data transformeert naar heldere inzichten - net zoals een katalysator chemische reacties versnelt! 😻

## 😻 Catalyse Functionaliteiten

- **🐈 CSV & Excel Upload & Analyse**: Upload CSV of Excel (.xlsx) bestanden en selecteer automatisch categorieën en response kolommen
- **😼 Slimme Categorisatie**: Multiselect interface voor categorie selectie (standaard alle geselecteerd)
- **😺 GPT-5-nano Integratie**: Gebruik het nieuwste GPT-5-nano model voor hoogkwalitatieve samenvattingen
- **😽 Custom Instructions**: Voeg aangepaste instructies toe voor specifieke analyse behoeften
- **🐈‍⬛ Flexibele Samenvatting Lengte**: Kies uit Kort/Middel/Lang opties of stel custom token limiet in (500-4000)
- **😹 Interactieve Visualisaties**: Donut charts en frequentietabellen met Plotly
- **😻 Export Mogelijkheden**: DOCX download van alle samenvattingen in één Catalyse rapport
- **😸 Smart Copy Functionaliteit**: JavaScript-gebaseerde copy-knoppen die samenvattingen direct naar het clipboard kopiëren
- **😼 Response Detail View**: Expanders per categorie om alle individuele responses in tabelvorm te bekijken
- **🐱 Data Insights**: Automatische statistieken per categorie (gemiddelde lengte, totaal characters, unieke responses)  
- **😺 Persistent Results**: Analyse resultaten blijven bewaard tijdens sessie - geen data verlies bij downloads
- **🙀 Session Management**: Smart state management voor naadloze gebruikerservaring
- **😾 Snowflake Compatible**: Optimaal ontworpen voor gebruik in Snowflake omgevingen

## 🚀 Installatie

1. **Installeer Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start de Applicatie**:
   ```bash
   streamlit run streamlit_app.py
   ```

## 🔑 API Key Configuratie

**BELANGRIJK**: Plaats je OpenAI API key in de sidebar van de applicatie:

1. Start de applicatie
2. Ga naar de sidebar (🔑 OpenAI Configuratie)
3. Voer je OpenAI API key in het password veld in
4. De applicatie is nu klaar voor gebruik

⚠️ **Snowflake Gebruikers**: De API key hoeft niet extra beveiligd te worden aangezien je werkt in een beveiligde Snowflake-omgeving.

## 📊 Gebruik

### Stap 1: Upload Bestand
- Click op "CSV of Excel bestand uploaden"
- Selecteer je CSV of Excel (.xlsx) bestand met categorieën en responses

### Stap 2: Kolom Selectie
- Kies de **categorie kolom** (bevat de categorieën die je wilt analyseren)
- Kies de **response kolom** (bevat de tekst data voor analyse)

### Stap 3: Analyse Configuratie
- Selecteer welke categorieën je wilt analyseren (standaard alle geselecteerd)
- **Kies Samenvatting Lengte**:
  - **Kort (1000 tokens)**: Beknopte samenvattingen, snel en efficiënt
  - **Middel (2000 tokens)**: Uitgebalanceerde lengte (standaard)
  - **Lang (3500 tokens)**: Uitgebreide, gedetailleerde samenvattingen  
  - **Custom**: Eigen output token limiet tussen 500-10000
  - **💡 Tip**: Input gebruikt volledige 400k context - ALLE data wordt geanalyseerd!
- Optioneel: Voeg custom instructions toe voor specifieke analyse wensen

### Stap 4: Analyseren
- Click op "🚀 Analyseren"
- Wacht terwijl GPT-5-nano elke categorie analyseert
- Bekijk de gestructureerde resultaten per categorie:
  - **Korte Samenvatting**: Hoofdlijn in 2-3 zinnen
  - **Hoofdpunten**: Gedetailleerde thema's met concrete toelichting
  - **Response Details**: Klik op de expander om alle individuele responses te bekijken

### Stap 5: Verdiepen & Export
- **Response Expander**: Bekijk alle responses per categorie in tabelvorm met statistieken
- **Smart Copy**: Klik op "📋 Kopieer" om samenvattingen direct naar het clipboard te kopiëren
- **Visual Feedback**: Zie "✅ Gekopieerd!" bevestiging na succesvolle kopie
- **DOCX Download**: Download alle samenvattingen als professioneel geformatteerd document

## 📈 Visualisaties & Data Views

De applicatie toont automatisch:
- **Donut Chart**: Visuele verdeling van alle categorieën
- **Frequentietabel**: Exacte aantallen en percentages per categorie
- **Response Metrics**: Aantal responses per geanalyseerde categorie
- **Response Detail Tables**: Alle individuele responses per categorie met:
  - Genummerde lijst van alle responses
  - Automatische hoogte-aanpassing voor overzichtelijkheid  
  - Statistieken: gemiddelde lengte, totaal characters, unieke responses

## 🛠️ Technische Details

### GPT-5-nano Specificaties
- **Context Window (Input)**: 400.000 tokens - ALLE data kan geanalyseerd worden!
- **Max Completion Tokens (Output)**: Instelbaar 500-10.000 tokens voor samenvatting lengte
- **Kosten**: $0.05 per miljoen input tokens, $0.40 per miljoen output tokens
- **Temperature**: Vaste waarde 1 (niet instelbaar - GPT-5-nano gebruikt alleen default waarde)
- **System Prompt**: Expert data analist die uitstekende, gestructureerde samenvattingen maakt

### Samenvatting Lengte Opties
- **Kort (1000 tokens)**: Snelle, beknopte samenvattingen voor overzicht
- **Middel (2000 tokens)**: Uitgebalanceerde lengte met voldoende detail (aanbevolen)
- **Lang (3500 tokens)**: Uitgebreide analyse met maximaal detail
- **Custom (500-10000)**: Volledige controle over samenvatting lengte

### Data Verwerking
- **Input**: GPT-5-nano's 400k context window - alle responses worden geanalyseerd
- **Output**: Samenvatting in jouw gewenste lengte
- **Geen Complexe Berekeningen**: Laat GPT-5-nano het werk doen!

### Output Structuur
GPT-5-nano genereert gestructureerde Markdown samenvattingen met:

```markdown
# 📊 Analyse: [Categorie]

## 📝 Korte Samenvatting
[3-5 heldere zinnen overzicht]

## 🔍 Hoofdpunten
### 1. [Belangrijk Thema]
### 2. [Tweede Thema] 
### 3. [Derde Thema]

## ⚡ Belangrijke Bevindingen
- **[Bevinding 1]**: [Details]
- **⚠️ Onzekerheden**: [Expliciete vermeldingen]
```

**Rich Text Features:**
- 🎨 **Gestylede containers** met professionele grijze kaders
- 📋 **Geïntegreerde kopieerbuttons** met hover-effecten
- 🏷️ **Gradient headers** met emoji indicators
- 📊 **Response counters** in badge styling
- 🔤 **Rich Markdown rendering** met custom CSS
- ✨ **Smooth transitions** en visual feedback

**Voordelen:**
- **Overzichtelijke scheiding** tussen verschillende categorieën
- **Direct kopieerbaar** - één klik voor volledige samenvatting
- **Professionele uitstraling** met moderne UI elementen
- **Responsive design** dat goed werkt op alle schermformaten

### Dependencies
- `streamlit>=1.28.0` - Web interface
- `openai>=1.10.0` - GPT-5-nano API
- `pandas>=2.0.0` - Data verwerking
- `plotly>=5.15.0` - Interactieve grafieken
- `python-docx>=1.1.0` - DOCX export
- `numpy>=1.24.0` - Numerieke berekeningen
- `openpyxl>=3.1.0` - Excel ondersteuning

### Copy Functionaliteit
- **Modern Clipboard API**: Gebruikt `navigator.clipboard` voor veilige kopie operaties
- **Fallback Support**: Automatische terugval naar `execCommand` voor oudere browsers
- **Veilige Escaping**: Tekst wordt correct ge-escaped voor JavaScript
- **Unieke Identifiers**: Elke copy-knop heeft een unieke functie om conflicten te voorkomen
- **Visual Feedback**: Real-time status updates en foutafhandeling

### API Troubleshooting

**Token Management:**
- **Parameter Updates**: Gebruikt `max_completion_tokens` (niet `max_tokens`)
- **400k Context Window**: Input + Output moet binnen 400.000 tokens blijven
- **Debug Info**: Tool toont geschatte token gebruik voor troubleshooting

**Veelvoorkomende Problemen:**

| Probleem | Oorzaak | Oplossing |
|----------|---------|-----------|
| "Geen samenvatting ontvangen" | Input + Output > 400k tokens | Verlaag output tokens of split data |
| "finish_reason: length" + lege output | Context window overschreden | Kies minder output tokens (500-1000) |
| Alleen output bij hoge tokens | Te veel input data voor lage tokens | Start met 'Lang' (3500) of Custom 5000+ |

**Debug Features:**
- **Token Calculator**: Toont geschatte input/output token gebruik
- **API Response Details**: finish_reason en content length
- **Realtime Warnings**: Als token limiet wordt benaderd

## 🔒 Beveiliging

Deze applicatie is ontworpen voor gebruik in beveiligde Snowflake omgevingen waar:
- API keys veilig kunnen worden ingevoerd via de UI
- Data processing binnen de beveiligde omgeving plaatsvindt
- Geen extra encryptie vereist is voor API key opslag

## 📝 Bestand Format Vereisten

Je CSV of Excel bestand moet bevatten:
- **Categorie kolom**: Kolom met categorienamen (bijv. "Type", "Department", "Status")
- **Response kolom**: Kolom met tekst data voor analyse (bijv. "Feedback", "Comments", "Description")

Voorbeeld bestandsstructuur (geldt voor zowel CSV als Excel):
```csv
Category,Response
Support,Customer reports login issues with the new system
Sales,Great meeting with potential client about our new product
Support,User cannot access dashboard after recent update
Marketing,Campaign performance exceeded expectations this quarter
```

**Voor Excel bestanden (.xlsx)**: Dezelfde kolomstructuur, de data kan in het eerste werkblad staan.

## 🚀 Ready to Use!

Je Streamlit applicatie is nu volledig functionaal en klaar voor gebruik in je Snowflake omgeving. Plaats je OpenAI API key en begin met het analyseren van je CSV of Excel data!
