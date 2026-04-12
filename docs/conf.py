# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -------------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "modCAM"
author = ""
copyright = "contributors to the modCAM project. This work is openly licensed via CC BY-SA 4.0. Code samples are licensed under CC0"
version = release = "latest"

# -- General configuration -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ["sphinx_copybutton", "sphinx_design", "sphinx.ext.intersphinx"]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

intersphinx_mapping = {
    "modcam-cpp": ("https://modcam-docs.readthedocs.io/projects/modcam-cpp/", None),
    "modcam-py": ("https://modcam-docs.readthedocs.io/projects/modcam-python/", None),
}
intersphinx_disabled_reftypes = ["*"]


# -- Options for HTML output ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_book_theme"
html_theme_options = {
    "repository_url": "https://github.com/modCAM/modcam-docs",
    "repository_branch": "main",
    "path_to_docs": "docs",
    "use_edit_page_button": True,
    "use_source_button": True,
    "use_issues_button": True,
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/modCAM",
            "icon": "fa-brands fa-square-github",
            "type": "fontawesome",
        },
    ],
}
