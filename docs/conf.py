# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import os
import sys
from datetime import date

project = 'Extreme-Addons'
copyright = f'{date.today().year}, Extreme Addons - VAT: IT03746390123'
author = 'Andrew_D'

sys.path.insert(0, os.path.abspath('../../..'))

# Inseriamo il percorso al file conf.py:
sys.path.append(os.path.relpath(os.path.dirname(__file__)))

from replace_youtube_iframes import replace_youtube_iframes

replace_youtube_iframes()

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration


extensions = []

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output


html_theme = "furo"

logo = os.path.join(os.path.relpath(os.path.dirname(__file__)), "_static", "_images", "logos",
                    "square_logo_wide.png")

html_logo = logo
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#e07b00",
        "color-brand-content": "#e07b00",
    },
    "dark_css_variables": {
        "color-brand-primary": "#f29120",
        "color-brand-content": "#f29120",
        "color-background-primary": "#121212",
        "color-background-secondary": "#1a1a1a",
        "color-background-hover": "#262626",
        "color-background-border": "#2d2d2d",
        "color-foreground-primary": "#ffffff",
        "color-foreground-secondary": "#b3b3b3",
    },
}

# Forza la modalita scura di default
html_js_files = [
    ("theme_force.js", {"defer": "defer"}),
]

html_theme_path = ["_themes", ]
html_static_path = ['_static']

html_favicon = "extreme_addons_32.ico"

html_css_files = [
    'css/custom.css',
]
