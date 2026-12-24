# CodeAlpha Language Translation Tool

A simple, responsive language translation application built with **Python** and **Streamlit** for CodeAlpha's Artificial Intelligence Internship — Task 1.

## Features

- Enter text in a clean, easy-to-use interface.
- Select source and target languages.
- Translate text using the MyMemory REST Translation API.
- Display the translated result clearly.
- Swap source and target languages.
- Copy the translated text.
- Listen to the translated text with browser text-to-speech.
- View the five most recent translations.
- Clear the input and result.
- Helpful validation and error messages.

## Technology

- Python
- Streamlit
- Requests
- MyMemory Translation API
- Browser Speech Synthesis API (text-to-speech)

## Project structure

```text
CodeAlpha_LanguageTranslationTool/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Run locally

### 1. Install Python

Use Python 3.9 or newer.

### 2. Open the project folder

Open this folder in VS Code, or open a terminal inside it.

### 3. Create a virtual environment (recommended)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal. Open that URL in your browser.

## Translation API

This project uses the **MyMemory Translation API**:

`https://api.mymemory.translated.net/get`

The app sends the text and selected language pair to the API and displays the returned `translatedText`.

- The free anonymous tier is limited to **5,000 characters per day**.
- Each translation request has a maximum input size of **500 UTF-8 bytes**.
- API availability and supported language pairs can vary.
- An internet connection is required for translation.

API documentation:
- https://mymemory.translated.net/doc/spec.php
- https://mymemory.translated.net/doc/usagelimits.php

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository named `CodeAlpha_LanguageTranslationTool`.
2. Upload the files and folders from this project to the repository root.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**.
5. Choose the repository, branch, and `app.py` as the main file.
6. Deploy the app.

The dependencies are listed in `requirements.txt`, so Streamlit Community Cloud can install them automatically.

## Notes

- No API key is required for the default free anonymous MyMemory usage tier.
- The free API has limits; it is intended for demonstrations and small projects, not high-volume production use.
- Text-to-speech uses the browser's built-in speech synthesis. Available voices depend on the user's browser and operating system.
- Translation quality can vary by language pair. Review important translations.

## CodeAlpha task coverage

| Task 1 requirement | Implementation |
|---|---|
| User interface for entering text | Text input area in `app.py` |
| Select source language | Source-language dropdown |
| Select target language | Target-language dropdown |
| Use a translation API | MyMemory REST API |
| Send text to API | HTTP GET request with text and language pair |
| Display translated response | Translation result panel |
| Optional copy feature | Copy translation button |
| Optional text-to-speech | Listen button using Speech Synthesis |

---

**Internship project:** CodeAlpha — Artificial Intelligence  
**Project:** Language Translation Tool
