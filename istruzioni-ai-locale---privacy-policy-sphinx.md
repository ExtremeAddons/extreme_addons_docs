# Istruzioni per l'AI Locale: Aggiunta Privacy Policy su tutti i progetti Sphinx

Esegui i seguenti passaggi in modo automatico su **tutti e 5 i progetti di documentazione Sphinx** (orchestratore + 4 addon).

---

## Step 1: Creare il file `privacy_policy.rst`

Nella cartella principale dei sorgenti Sphinx di ciascun progetto (di norma `docs/`, nella stessa directory di `conf.py`), crea il file `privacy_policy.rst` con il seguente contenuto esatto.

Nota: la direttiva `:orphan:` in cima è intenzionale, perché permette a Sphinx di compilare `privacy_policy.html` senza generare warning e senza dover sporcare il menu laterale (`toctree`).

```rst
:orphan:

Privacy & Cookie Policy
=======================

*Last updated: December 2026*

This Privacy and Cookie Policy explains how personal data is handled when you visit this documentation website, in accordance with Regulation (EU) 2016/679 (GDPR) and the guidelines of the Italian Data Protection Authority (*Garante per la protezione dei dati personali*).

1. Data Controller
------------------

The Data Controller responsible for this documentation website is:

* **Data Controller:** Andrea Donati (Extreme Addons)
* **Address:** Viale dei Tigli 12, 21014 Laveno-Mombello (VA), Italy
* **VAT Number (Partita IVA):** IT03746390123
* **Contact Email (PEC / Privacy):** andreadonati@postecert.it

2. No Profiling Cookies and No Tracking
---------------------------------------

This documentation website **does not use profiling cookies, marketing cookies, or third-party analytics trackers** (such as Google Analytics or advertising pixels).

Because no non-essential or profiling cookies are installed on your device, a cookie consent banner is not required under European and Italian privacy regulations.

3. Hosting, Server Logs, and Technical Data
-------------------------------------------

This documentation is hosted on **Read the Docs** (`readthedocs.org`).

* **Server Logs:** As part of normal internet operations, the hosting infrastructure automatically processes technical data such as your IP address, browser type, operating system, and request timestamps to deliver web pages securely and prevent abuse. This processing is based on the legitimate interest of ensuring website security and functionality (Art. 6(1)(f) GDPR).
* **Technical Cookies:** The platform may use strictly necessary technical cookies or local storage solely to ensure proper site navigation and documentation rendering.
* **Contextual Advertising (Read the Docs Free Tier):** Read the Docs may display contextual advertisements provided by EthicalAds. According to the hosting provider, these ads are strictly contextual (based solely on the content of the page) and do not use tracking cookies or behavioral profiling.

For more information on how Read the Docs handles infrastructure data, please refer to the `Read the Docs Privacy Policy <https://docs.readthedocs.io/en/stable/privacy-policy.html>`_.

4. External Links and YouTube Video Previews
--------------------------------------------

Tutorial videos referenced in this documentation are **not** embedded via live third-party iframes.

* All video thumbnails are hosted locally as static images on this website.
* No data is transmitted to Google or YouTube while you browse this documentation.
* Clicking on a video preview opens the video directly on **YouTube** (`youtube.com`) in a new browser tab. Once you leave this documentation and visit YouTube or any other external website (such as SuperHive, Gumroad, or Blender Market), your navigation is governed exclusively by the privacy policy of that third-party platform.

5. Your Rights Under GDPR
-------------------------

Under Articles 15–22 of the GDPR, you have the right to:

* Access any personal data held about you;
* Request rectification or erasure of your data;
* Request restriction of processing or object to processing;
* Lodge a complaint with a supervisory authority — in Italy, the **Garante per la protezione dei dati personali** (`www.garanteprivacy.it`).

To exercise any of these rights or ask questions about this policy, please contact the Data Controller at the email address listed in Section 1.
```

---

## Step 2: Aggiungere il link nel footer tramite `_templates/layout.html`

In ciascun progetto:

1. Verifica che esista la cartella `docs/_templates/`. Se non esiste, creala.
2. Verifica che in `docs/conf.py` sia presente la riga `templates_path = ['_templates']`.
3. Apri `docs/_templates/layout.html` (o crealo se non esiste).
4. **Non rimuovere** eventuali stili `<style>` o personalizzazioni già presenti. Inserisci il link alla Privacy Policy all'interno di `{% block footer %}` (subito dopo `{{ super() }}`).

Esempio del risultato atteso in `docs/_templates/layout.html`:

```html
{% extends "!layout.html" %}
  {% block footer %}
  {{ super() }}
  <div style="margin-top: 12px; font-size: 0.9em;">
    <a href="{{ pathto('privacy_policy') }}">Privacy &amp; Cookie Policy</a>
  </div>

  <style>
    /* Mantieni qui eventuali regole CSS già presenti nel progetto */
    .wy-side-nav-search, .wy-nav-top {
      background: #222222;
    }
    .wy-nav-side {
      background: #222222;
    }
  </style>
{% endblock %}
```

---

## Step 3: Verifica finale per ogni progetto

Al termine delle modifiche su tutti e 5 i progetti:

1. Esegui una build locale di Sphinx (es. `sphinx-build -b html docs docs/_build/html`) per verificare che non ci siano errori o warning.
2. Controlla che il file `docs/_build/html/privacy_policy.html` venga generato correttamente.
3. Verifica che il link **Privacy & Cookie Policy** nel footer funzioni sia dalla home page sia dalle pagine in eventuali sottocartelle (grazie alla funzione `pathto('privacy_policy')`).