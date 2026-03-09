# 🖼️ Image Converter

![Windows](https://img.shields.io/badge/Windows-EXE_Available-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkgreen.svg)
![Pillow](https://img.shields.io/badge/ImageProcessing-Pillow-orange.svg)

Un'applicazione Desktop moderna, veloce e intuitiva per la conversione di immagini. Grazie a un'interfaccia grafica asincrona, permette di convertire singole immagini o intere cartelle senza blocchi del sistema.

*(Inserisci qui uno screenshot della tua app: `![Screenshot dell'app](link_all_immagine.png)`)*

## 📥 Download Rapido (Per utenti Windows)
Non vuoi installare Python o usare il terminale? Nessun problema!
Puoi scaricare direttamente l'applicazione pronta all'uso:

1. Vai nella sezione **Releases** di questo repository (sulla destra).
2. Scarica il file `ImageConverter.exe` (o il file `.zip` contenente l'eseguibile).
3. Fai doppio clic sul file scaricato per avviare subito il programma. Non è richiesta alcuna installazione!

---

## ✨ Funzionalità Principali

- **Elaborazione in Batch**: Seleziona e converti decine di immagini contemporaneamente.
- **Interfaccia Asincrona (Non-blocking)**: L'app rimane reattiva durante la conversione e mostra una barra di avanzamento in tempo reale.
- **Controllo Qualità**: Regola con precisione il livello di compressione (da 1 a 100) per i formati *lossy* (come JPEG e WEBP).
- **Gestione Intelligente della Trasparenza**: L'app sostituisce automaticamente il canale Alpha (sfondo trasparente) con uno sfondo bianco quando converti in formati che non supportano la trasparenza (es. da PNG a JPEG), evitando crash o errori visivi.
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

---

## 💻 Per Sviluppatori: Installazione ed Esecuzione dal Sorgente

Se desideri eseguire il programma dal codice sorgente o modificarlo, segui questi passaggi:

### Prerequisiti
Assicurati di avere **Python 3** installato sul tuo sistema. 

### Setup
1. Clona questo repository o scarica i file sorgente.
2. Apri il terminale, naviga nella cartella del progetto e installa le dipendenze:

```bash
pip install -r requirements.txt
