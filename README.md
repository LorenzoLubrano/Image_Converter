# 🖼️ Image Converter

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkgreen.svg)
![Pillow](https://img.shields.io/badge/ImageProcessing-Pillow-orange.svg)

Un'applicazione Desktop moderna, veloce e intuitiva per la conversione di immagini, costruita in Python. Grazie a un'interfaccia grafica asincrona, permette di convertire singole immagini o intere cartelle senza blocchi del sistema.

*(Inserisci qui uno screenshot della tua app: `![Screenshot dell'app](link_all_immagine.png)`)*

## ✨ Funzionalità Principali

- **Elaborazione in Batch**: Seleziona e converti decine di immagini contemporaneamente.
- **Interfaccia Asincrona (Non-blocking)**: L'app rimane reattiva durante la conversione e mostra una barra di avanzamento in tempo reale.
- **Controllo Qualità**: Regola con precisione il livello di compressione (da 1 a 100) per i formati *lossy* (come JPEG e WEBP).
- **Gestione Intelligente della Trasparenza**: Convertire un PNG trasparente in JPEG? Nessun problema. L'app sostituisce automaticamente il canale Alpha (sfondo trasparente) con uno sfondo bianco per evitare crash o artefatti visivi.
- **Output Flessibile**: Scegli liberamente la cartella di destinazione o salva i nuovi file accanto a quelli originali.

## 📦 Formati Supportati

L'applicazione gestisce in lettura e scrittura i formati più comuni e quelli di nuova generazione ad altissima efficienza:

- **AVIF** (Altissima Efficienza)
- **WEBP** (Ottimizzato per il Web)
- **JPEG / JPG**
- **PNG**
- **BMP**
- **TIFF**
- **GIF**

## 🚀 Installazione e Avvio

### Prerequisiti
Assicurati di avere **Python 3** installato sul tuo sistema. 

### Setup
1. Clona questo repository o scarica i file sorgente.
2. Apri il terminale, naviga nella cartella del progetto e installa le dipendenze:

```bash
pip install -r requirements.txt
