# Image Converter

Un'applicazione Desktop moderna per la conversione di immagini, costruita in Python con `customtkinter` e `Pillow`.

## Formati Supportati
L'applicazione supporta la conversione in e da i seguenti formati:
- **JPEG**
- **PNG**
- **WEBP**
- **AVIF**
- **BMP**
- **TIFF**
- **GIF**

*Nota: La conversione da formati che supportano trasparenze (come PNG con canale Alpha, RGBA) a formati che non la supportano (come JPEG e BMP) sostituisce automaticamente lo sfondo trasparente con uno sfondo bianco per evitare errori di conversione.*

## Funzionalità
- **Selezione Multipla**: Converti più immagini contemporaneamente.
- **Cartella di Output Personalizzabile**: Scegli dove salvare i file o lasciali nella directory originale.
- **Regolazione Qualità**: Modifica il livello di qualità (1-100) per i formati con perdita di dati (JPEG, WEBP).
- **Interfaccia Asincrona**: L'interfaccia non si blocca durante il processo di conversione e mostra una barra di avanzamento del lavoro in tempo reale.

## Installazione (Prerequisiti)

Assicurati di aver installato Python 3 sul tuo computer.

Avvia una finestra di terminale/prompt dei comandi e spostati nella cartella del progetto, quindi installa le dipendenze richieste:
```bash
python -m pip install -r requirements.txt
```

## Come Avviare l'Applicazione

Nel terminale, una volta nella cartella del progetto, avvia il programma eseguendo:
```bash
python main.py
```
Apparirà l'interfaccia utente grafica. Seleziona le immagini tramite "Select Images", scegli le impostazioni di tuo gradimento, e clicca "Convert" per avviare il processo.
