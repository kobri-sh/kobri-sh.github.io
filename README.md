# kobri-sh.github.io

The website of KobriSH: the home page and the privacy policy, in English (top folder) and Arabic (`ar/`).

- Don't edit the `.html` files by hand. The words are in `_build/texts.py`; after changing them run
  `python3 _build/pages.py`.
- The site's address, the Google Play link and the release that the download buttons point at (`RELEASE`, a tag of
  kobri-sh/kobrish) are at the top of `_build/pages.py`. After each release, change the tag, run the script and publish.
- The pictures come from `docs/` of the app's repositories (demo data only), checked out beside this one:
  `python3 _build/pictures.py` (needs Pillow) copies them after `make guide-shots` there.
