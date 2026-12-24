import html
import json
from datetime import datetime
import requests
import streamlit as st
import streamlit.components.v1 as components


# ----------------------------- App configuration -----------------------------
st.set_page_config(
    page_title="Lingua — Language Translator",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

API_URL = "https://api.mymemory.translated.net/get"
MAX_REQUEST_BYTES = 500

LANGUAGES = {
    "Arabic": "ar",
    "Bengali": "bn",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Czech": "cs",
    "Danish": "da",
    "Dutch": "nl",
    "English": "en",
    "Finnish": "fi",
    "French": "fr",
    "German": "de",
    "Greek": "el",
    "Gujarati": "gu",
    "Hebrew": "he",
    "Hindi": "hi",
    "Hungarian": "hu",
    "Indonesian": "id",
    "Italian": "it",
    "Japanese": "ja",
    "Korean": "ko",
    "Malay": "ms",
    "Marathi": "mr",
    "Norwegian": "no",
    "Persian": "fa",
    "Polish": "pl",
    "Portuguese": "pt",
    "Romanian": "ro",
    "Russian": "ru",
    "Spanish": "es",
    "Swedish": "sv",
    "Tamil": "ta",
    "Telugu": "te",
    "Thai": "th",
    "Turkish": "tr",
    "Ukrainian": "uk",
    "Urdu": "ur",
    "Vietnamese": "vi",
}

LANGUAGE_NAMES = list(LANGUAGES.keys())
LANGUAGE_CODES = {name: code for name, code in LANGUAGES.items()}

# ----------------------------- Styling -----------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #172033;
        --muted: #65728a;
        --accent: #536dfe;
        --accent-dark: #3d55df;
        --surface: #ffffff;
        --line: #e7ebf4;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 10% 0%, rgba(83,109,254,.11), transparent 28%),
            radial-gradient(circle at 95% 5%, rgba(25,190,180,.10), transparent 25%),
            #f5f7fc;
        color: var(--ink);
    }

    .block-container {
        max-width: 1120px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    #MainMenu, footer {visibility: hidden;}

    .hero {
        text-align: center;
        padding: 1.1rem 0 1.6rem;
    }

    .hero-pill {
        display: inline-block;
        padding: .38rem .8rem;
        border: 1px solid #dfe5ff;
        border-radius: 999px;
        color: #465bd2;
        background: #eef1ff;
        font-size: .78rem;
        font-weight: 700;
        letter-spacing: .04em;
    }

    .hero h1 {
        color: #172033;
        font-size: clamp(2.25rem, 5vw, 3.25rem);
        line-height: 1.1;
        letter-spacing: -.055em;
        margin: .85rem 0 .55rem;
        font-weight: 800;
    }

    .hero p {
        color: #65728a;
        font-size: 1.02rem;
        margin: 0 auto;
        max-width: 620px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid #e6eaf3;
        border-radius: 18px;
        background: rgba(255,255,255,.92);
        box-shadow: 0 12px 32px rgba(30, 47, 90, .055);
    }

    div[data-testid="stTextArea"] textarea {
        border: 1px solid #e5e9f2;
        border-radius: 13px;
        background: #fbfcff;
        color: #172033;
        font-size: 1rem;
        line-height: 1.55;
        padding: 1rem;
    }

    div[data-testid="stTextArea"] textarea:focus {
        border-color: #8a9aff;
        box-shadow: 0 0 0 2px rgba(83,109,254,.11);
    }

    div[data-testid="stSelectbox"] > div > div {
        border-radius: 11px;
        border-color: #e3e8f1;
        background: #fff;
    }

    .section-label {
        color: #56627a;
        font-size: .79rem;
        font-weight: 800;
        letter-spacing: .08em;
        text-transform: uppercase;
        margin: .15rem 0 .55rem;
    }

    .output-label {
        color: #56627a;
        font-size: .79rem;
        font-weight: 800;
        letter-spacing: .08em;
        text-transform: uppercase;
        margin: 0 0 .55rem;
    }

    .output-text {
        min-height: 190px;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        padding: 1rem;
        border: 1px solid #e5e9f2;
        border-radius: 13px;
        background: #f8faff;
        color: #172033;
        font-size: 1rem;
        line-height: 1.65;
    }

    .empty-output {
        color: #98a2b5;
        font-style: italic;
    }

    .hint {
        color: #758198;
        font-size: .8rem;
    }

    div.stButton > button {
        border-radius: 11px;
        border: 1px solid #dfe4f1;
        min-height: 2.65rem;
        font-weight: 700;
        transition: .15s ease;
    }

    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #536dfe, #4057e8);
        border: 0;
        color: #fff;
        box-shadow: 0 7px 16px rgba(83,109,254,.22);
    }

    div.stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #4057e8, #344bd1);
        border: 0;
        color: #fff;
        transform: translateY(-1px);
    }

    .footer-note {
        color: #8892a5;
        text-align: center;
        font-size: .78rem;
        margin-top: 1.3rem;
        line-height: 1.6;
    }

    @media (max-width: 700px) {
        .block-container {padding-top: 1.2rem;}
        .hero {padding-top: .3rem;}
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- Session state -----------------------------
defaults = {
    "input_text": "",
    "translated_text": "",
    "history": [],
    "last_source": "English",
    "last_target": "Hindi",
    "translation_error": "",
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def swap_languages():
    """Swap the selected languages and use the previous result as new input."""
    source = st.session_state.get("source_language", "English")
    target = st.session_state.get("target_language", "Hindi")
    old_translation = st.session_state.get("translated_text", "")

    st.session_state["source_language"] = target
    st.session_state["target_language"] = source

    if old_translation:
        st.session_state["input_text"] = old_translation
        st.session_state["translated_text"] = ""


def clear_app():
    """Clear the input, previous result, and error message."""
    st.session_state["input_text"] = ""
    st.session_state["translated_text"] = ""
    st.session_state["translation_error"] = ""


def translate_with_mymemory(text: str, source_code: str, target_code: str) -> str:
    """Request a translation from the MyMemory REST API."""
    response = requests.get(
        API_URL,
        params={
            "q": text,
            "langpair": f"{source_code}|{target_code}",
            "mt": "1",
        },
        headers={"User-Agent": "CodeAlpha-Language-Translation-Tool/1.0"},
        timeout=25,
    )
    response.raise_for_status()

    try:
        payload = response.json()
    except ValueError as exc:
        raise RuntimeError("The translation service returned an unreadable response.") from exc

    status = payload.get("responseStatus")
    if status != 200:
        detail = payload.get("responseDetails") or "The selected language pair may not be available."
        raise RuntimeError(str(detail))

    translated = payload.get("responseData", {}).get("translatedText", "")
    translated = html.unescape(str(translated)).strip()

    if not translated:
        raise RuntimeError("No translation was returned. Please try a shorter text or another language pair.")

    return translated


def render_copy_and_speech_controls(text: str, language_code: str):
    """Render browser-based copy and text-to-speech buttons."""
    text_json = (
        json.dumps(text, ensure_ascii=False)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    language_json = json.dumps(language_code)

    component_html = f"""
    <div style="display:flex;align-items:center;gap:9px;flex-wrap:wrap;
                font-family:Arial,sans-serif;padding:4px 0;">
      <button id="copyTranslation" type="button"
        style="border:1px solid #dfe4f1;background:#fff;border-radius:9px;
               padding:9px 14px;font-weight:700;color:#27334d;cursor:pointer;">
        Copy translation
      </button>
      <button id="speakTranslation" type="button"
        style="border:1px solid #dfe4f1;background:#fff;border-radius:9px;
               padding:9px 14px;font-weight:700;color:#27334d;cursor:pointer;">
        ▶ Listen
      </button>
      <span id="translationActionStatus"
        style="font-size:12px;color:#64718a;"></span>
    </div>

    <script>
      const translatedText = {text_json};
      const speechLanguage = {language_json};
      const statusLabel = document.getElementById("translationActionStatus");

      document.getElementById("copyTranslation").addEventListener("click", async () => {{
        try {{
          await navigator.clipboard.writeText(translatedText);
          statusLabel.textContent = "Copied to clipboard";
        }} catch (error) {{
          statusLabel.textContent = "Clipboard access is unavailable in this browser";
        }}
      }});

      document.getElementById("speakTranslation").addEventListener("click", () => {{
        if (!("speechSynthesis" in window) || !("SpeechSynthesisUtterance" in window)) {{
          statusLabel.textContent = "Text-to-speech is not supported in this browser";
          return;
        }}
        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(translatedText);
        utterance.lang = speechLanguage;
        utterance.onstart = () => statusLabel.textContent = "Playing audio…";
        utterance.onend = () => statusLabel.textContent = "Playback finished";
        utterance.onerror = () => statusLabel.textContent = "Could not play this language";
        window.speechSynthesis.speak(utterance);
      }});
    </script>
    """
    components.html(component_html, height=55, scrolling=False)


# ----------------------------- Main interface -----------------------------
st.markdown(
    """
    <div class="hero">
      <span class="hero-pill">CODEALPHA · ARTIFICIAL INTELLIGENCE</span>
      <h1>Language Translator</h1>
      <p>Translate text between languages with a clean, simple workspace.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container(border=True):
    # Language selectors
    left, middle, right = st.columns([5, 1, 5], vertical_alignment="bottom")

    with left:
        st.markdown('<div class="section-label">Translate from</div>', unsafe_allow_html=True)
        source_language = st.selectbox(
            "Source language",
            LANGUAGE_NAMES,
            index=LANGUAGE_NAMES.index("English"),
            key="source_language",
            label_visibility="collapsed",
        )

    with middle:
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        st.button(
            "⇄",
            help="Swap source and target languages",
            use_container_width=True,
            on_click=swap_languages,
        )

    with right:
        st.markdown('<div class="section-label">Translate to</div>', unsafe_allow_html=True)
        target_language = st.selectbox(
            "Target language",
            LANGUAGE_NAMES,
            index=LANGUAGE_NAMES.index("Hindi"),
            key="target_language",
            label_visibility="collapsed",
        )

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    input_col, output_col = st.columns(2, gap="large")

    with input_col:
        st.markdown('<div class="output-label">Your text</div>', unsafe_allow_html=True)
        source_text = st.text_area(
            "Text to translate",
            key="input_text",
            height=220,
            placeholder="Type or paste the text you want to translate…",
            label_visibility="collapsed",
        )
        byte_count = len(source_text.encode("utf-8"))
        st.markdown(
            f'<div class="hint">{byte_count} / {MAX_REQUEST_BYTES} bytes · '
            f'{len(source_text)} characters</div>',
            unsafe_allow_html=True,
        )

    with output_col:
        st.markdown('<div class="output-label">Translation</div>', unsafe_allow_html=True)
        if st.session_state["translated_text"]:
            output = html.escape(st.session_state["translated_text"]).replace("\n", "<br>")
            st.markdown(f'<div class="output-text">{output}</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<div class="output-text empty-output">Your translation will appear here…</div>',
                unsafe_allow_html=True,
            )
        st.markdown(
            f'<div class="hint">Result: {target_language}</div>',
            unsafe_allow_html=True,
        )

    if byte_count > MAX_REQUEST_BYTES:
        st.warning(
            "This API accepts up to 500 UTF-8 bytes per request. "
            "Please shorten the text before translating."
        )

    button_col, clear_col = st.columns([3, 1])
    with button_col:
        translate_clicked = st.button(
            "Translate text  →",
            type="primary",
            use_container_width=True,
            disabled=(not source_text.strip() or byte_count > MAX_REQUEST_BYTES),
        )
    with clear_col:
        st.button("Clear", use_container_width=True, on_click=clear_app)

    if translate_clicked:
        source_code = LANGUAGE_CODES[source_language]
        target_code = LANGUAGE_CODES[target_language]

        if source_code == target_code:
            st.session_state["translated_text"] = source_text.strip()
            st.session_state["translation_error"] = ""
        else:
            try:
                with st.spinner("Translating your text…"):
                    result = translate_with_mymemory(
                        source_text.strip(),
                        source_code,
                        target_code,
                    )
                st.session_state["translated_text"] = result
                st.session_state["translation_error"] = ""
                st.session_state["last_source"] = source_language
                st.session_state["last_target"] = target_language
                st.session_state["history"].insert(
                    0,
                    {
                        "source": source_language,
                        "target": target_language,
                        "original": source_text.strip(),
                        "translated": result,
                        "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
                    },
                )
                st.session_state["history"] = st.session_state["history"][:5]
            except requests.exceptions.Timeout:
                st.session_state["translation_error"] = (
                    "The translation service took too long to respond. Please try again."
                )
            except requests.exceptions.RequestException:
                st.session_state["translation_error"] = (
                    "Could not connect to the translation service. Check your internet connection "
                    "and try again."
                )
            except RuntimeError as error:
                st.session_state["translation_error"] = str(error)

        st.rerun()

    if st.session_state["translation_error"]:
        st.error(st.session_state["translation_error"])

    if st.session_state["translated_text"]:
        st.markdown("<div style='height:5px'></div>", unsafe_allow_html=True)
        render_copy_and_speech_controls(
            st.session_state["translated_text"],
            LANGUAGE_CODES.get(target_language, "en"),
        )

# ----------------------------- Translation history -----------------------------
if st.session_state["history"]:
    with st.expander("Recent translations"):
        for index, item in enumerate(st.session_state["history"], start=1):
            st.markdown(
                f"**{index}. {item['source']} → {item['target']}**  \n"
                f"<span style='color:#8993a5;font-size:12px'>{item['time']}</span>",
                unsafe_allow_html=True,
            )
            st.write(f"**Original:** {item['original']}")
            st.write(f"**Translated:** {item['translated']}")
            if index != len(st.session_state["history"]):
                st.divider()

st.markdown(
    """
    <div class="footer-note">
      Powered by the MyMemory Translation API · Free anonymous usage has daily and
      per-request limits.<br>
      Please review important translations before using them in formal or sensitive contexts.
    </div>
    """,
    unsafe_allow_html=True,
)
