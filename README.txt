natal - Render deployment, prepared 2026-12-04

License: AGPL-3.0-only for application code. Original authors retain copyright.
Dependencies retain their original license notices inside third_party source archives.
Swiss Ephemeris: Astrodienst AG, Dieter Koch and Alois Treindl.
https://www.astro.com/swisseph/swephinfo_e.htm
https://www.gnu.org/licenses/agpl-3.0.html

Deployment settings:
Language: Python 3; compute: Free; branch: main; root directory: blank
Build command: pip install -r requirements.txt && python build.py
Start command: python app.py
Secret environment variable: NATAL_PASSWORD (choose your own value in Render)
Login username: natal
Do not commit your password or environment settings to GitHub.
The .python-version file selects Python 3.12; include it in the repository.

The app is adapted from natal_layout_restored.ipynb, the restored Colab version.
Calculation functions, interpretation dictionary, UI CSS, mobile behavior,
alignment JavaScript and animation are unchanged. Only hosting adapters change:
- Dependencies install in the build, not notebook cells.
- natal.png is read next to app.py; Google Drive is not accessed.
- Password comes from NATAL_PASSWORD; Colab Secrets is not accessed.
- The server listens on 0.0.0.0 and Render's PORT without a Gradio tunnel.
- app.py stays running as the web process instead of a notebook background process.
- build.py creates the source ZIP before deployment, not at each wake-up.

Source Code & License downloads dist/natal-source.zip. This archive includes
the actual app.py and build.py, requirements, exact installed dependency versions,
same-version upstream source archives, their licenses, the supplied cover,
an editable interpretation JSON and SHA-256 checksums. Rebuild after code changes.
Only the explicit source-file list and public dependency sources are included.
Secrets, runtime environment, notebooks, execution history and user inputs are excluded.
No generated source ZIP or dependency archives need to be uploaded to GitHub.

Reproduction: install Python 3.12, pip install -r requirements.txt, then
python build.py; set NATAL_PASSWORD in your environment; python app.py.
For the exact deployed dependency versions use requirements-lock.txt from the
downloaded source archive. Internet access is needed during the build.
Python/pip and Render are hosting/build tools, not distributed components.
If a dependency source cannot be obtained or verified, the build must fail.

The cover PNG is re-encoded to remove metadata while preserving RGBA pixels.
The operator is responsible for permission to redistribute the cover and text.
Render Free has resource, traffic and idle-sleep limits. Deployment is not yet
verified live; check logs, app login, chart generation and source download.
