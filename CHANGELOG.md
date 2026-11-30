# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Dates formatted as YYYY-MM-DD as per [ISO standard](https://www.iso.org/iso-8601-date-and-time-format.html).

## v2.0.0 - 2026-11-30

Updated book to align with HSMA-7 and changes to streamlit.

### Added

* Wrap all `stlite-quarto` outputs with a blue box and header making it clear it is loading and will be an interactive app (#15).
* Add exercise files and solutions from `h6_7b_web_apps_1`.
* Add new page on spinner/progress/status (#31).
* Add new page on embedding apps in Quarto (#19).
* Add new page on user authentication (#43).

### Changed

* Throughout the book, amended titles and formatting for readability.
* Rewrite homepage to link to new HSMA-7 modules.
* Update data and authors.
* Images now all `lightbox=True` and new `.box` with CSS styling that centres and gives images a frame to make them more distinct on the page.
* Run `ruff format` and `ruff check --fix`.
* Improved details around location of `.streamlit` folder (#8).
* Acknowledge `quarto-stlite` (#22).
* Rewrote stlite GitHub page (#42).
* Rewrote buttons/forms page to remove HSMA-6 DES and to add a forms example (#29).
* Rewrote `app_colours.qmd` with new theme parameters (and removed gif making template config from app settings - this is no longer an option).
* Add icons to metrics (#28).
* Rewrote abstract in `CITATION.cff`.
* Update logos page with recent streamlit features for logos and CSS hack for super large logo (#13).
* Update fonts page as can now set in `config.toml` (#25).
* Change data URLs from bergam0t to hsma-programme (#39).
* For Streamlit Community Cloud page, add sections on Dan's spaCy fix (#5), quarto workaround (#20) and quarto report code and explanation (#26).
* On `partial_reruns.qmd`, add on_click ignore and fragment workaround for download buttons (#30).
* For editable dataframes, add section on `column_config`.
* Replace deprecated `use_container_width` with `width` (or remove, as new default behaviour is equivalent to `use_container_width=True`).
* Use `st.html` instead of `unsafe_allow_html=True`.
* On sidebar page, update colour/font to use `config.toml`.
* Add `st.grid()` to metrics page.
* On metrics page, explain where to initialise and how to persist widget values using `persist_state` (or older callback approach #24).

### Removed

* Removed MCQ (as only a few on one page, and uses R, etc., makes set-up more complicated).
* Removed DES pages.
* Removed empty pages - set up as GitHub issue instead (#43).
* Removed `references.bib` and references page as not used.
* Remove HSMA-6-specific references.
* On streamlit community cloud page, removed warning that you can't change Python version (you now can).
* On bidirectional page, removed warning as feature now established.

### Fixed

* Replace broken embedding of Streamlit website with screenshots.
* Resolve stlite-python errors (e.g., missing micropip, invalid import syntax)
* Removed brackets from `@fragment()` (#2).
* Fix `axis_options` bug in `partial_reruns.qmd` (#1).
* Fix the sidebar expander enlargement custom CSS.
* Redeployed streamlit community cloud apps from `streamlit_book` (as seemed to all be broken - likely related to prior repository move) (#40).
* Add missing `species_options` in penguin apps.

## v1.1.0 - 2026-11-25

Book content remains unchanged - but repository has been reorganised.

### Added

* Add GitHub action to automate build and deployment to GitHub pages.
* Add `CHANGELOG.md`, `README.md` and `CITATION.cff`.

### Changed

* All content for creating book moved into `book/`, to make it easier to navigate key files (`README.md, `requirements.txt`, etc.) in the repository root.
* Pinned packages in `requirements.txt`.
* Organised `assets/` into e.g., `images/`, `gif/`, etc.
* Moved fonts, logos, geojson, geopkg, bib and css into `assets/`.
* Moved csv files into `datasets/`.

### Removed

* Removed `docs/` and `_freeze/` folders plus some quarto render files for exercise 3 and 4 (as we now build from GitHub action, so don't need them, which in turn makes repository simpler/less stuff).
* Removed R webexercises as not used.
* Removed `test/`.

## v1.0.0 - 2025-05-13

Final version of book for HSMA-6.