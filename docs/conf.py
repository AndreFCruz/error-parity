# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'error-parity'
copyright = '2023, AndreFCruz'
author = 'AndreFCruz'

# Import package version programmatically
import os
import sys
from pathlib import Path
sys.path.insert(0, os.path.abspath('../'))
# Avoid importing the package to read the version (prevents heavy deps at build time)
version_ns = {}
version_file = Path(__file__).resolve().parents[1] / 'error_parity' / '_version.py'
with version_file.open('rb') as vf:
    exec(vf.read(), version_ns)
release = version_ns.get('__version__', '0.0.0')
version = release

# Optionally copy examples into the documentation folder (disabled by default)
import shutil
if os.environ.get('COPY_EXAMPLES_TO_DOCS') == '1':
    shutil.copytree(src="../examples", dst="examples", dirs_exist_ok=True)

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx_rtd_theme',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.coverage',
    'sphinx.ext.napoleon',
    'sphinx.ext.autosectionlabel',
    'sphinx.ext.viewcode',
    'sphinx.ext.githubpages',
    'sphinx.ext.intersphinx',
    'sphinx_copybutton',
    'myst_parser',
    'nbsphinx',             # for rendering jupyter notebooks
    'sphinx_gallery.load_style',
    'sphinx_autodoc_typehints',  # needs to be AFTER napoleon
    'numpydoc',
    'IPython.sphinxext.ipython_console_highlighting',   # current work-around for syntax-highlighting on jupyter notebooks
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'examples/**', '**/*.ipynb']

autoclass_content = 'both'

# Generate autosummary stub pages for API
autosummary_generate = True

# Autodoc behavior
autodoc_member_order = 'bysource'
autodoc_default_options = {
    'members': True,
    'undoc-members': False,
    'show-inheritance': True,
}

# MyST configuration (for Markdown + $...$ math)
myst_enable_extensions = [
    'dollarmath',
    'colon_fence',
    'linkify',
]
myst_heading_anchors = 3

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_js_files = [
    'custom.js',    # custom JS file
]

html_theme_options = {
    'collapse_navigation': False,
    'navigation_depth': 3,
    'titles_only': False,
}

# nbsphinx configuration
nbsphinx_execute = 'never'  # Set to 'always' if you want to execute the notebooks during the build process
nbsphinx_requirejs_path = ''  # avoid external require.js
nbsphinx_allow_errors = True  # continue if notebook has issues

# numpydoc configuration
numpydoc_show_class_members = False

# Intersphinx mappings for cross-references to external projects
intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
    'numpy': ('https://numpy.org/doc/stable/', None),
    'scipy': ('https://docs.scipy.org/doc/scipy/', None),
    'sklearn': ('https://scikit-learn.org/stable/', None),
    'cvxpy': ('https://www.cvxpy.org/', None),
}

# Copybutton configuration to strip prompts from copied code
copybutton_prompt_text = r'>>> |\\.\\.\\. '
copybutton_prompt_is_regexp = True

# Mock heavy optional dependencies so autodoc works without installing them
autodoc_mock_imports = [
    'numpy',
    'scipy',
    'sklearn',
    'cvxpy',
    'matplotlib',
    'seaborn',
    'pandas',
]
