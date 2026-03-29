# Egypt Holidays Extractor & Localizer

A specialized Python utility designed to automate the extraction of holiday localized strings and convert them into standard JSON formats. This project is part of my contribution to the **GSoC 2026** project: *Generate l10n file on per locale basis*.

##  Purpose
The main goal of this tool is to bridge the gap between hardcoded holiday definitions and dynamic localization files (`.json`). By automating the extraction process, we:
* **Reduce Human Error:** No more manual copying of holiday names.
* **Streamline Localization:** Easily generate `ar_EG.json` and other locale files.
* **Consistency:** Ensure that all holiday strings follow the project's standard translation patterns.

##  How it Works
The script uses **Regular Expressions (Regex)** to parse source code files, specifically looking for the `tr()` translation wrapper. It then organizes these strings into a structured JSON format that can be directly integrated into the main application.

### Key Features:
- **Regex-based Extraction:** Precisely captures localized names.
- **UTF-8 Support:** Full support for Arabic characters to ensure correct rendering.
- **Clean Output:** Generates formatted JSON with proper indentation.

## Project Structure
* `egypt_holidays_extractor.py`: The core logic for parsing and extraction.
* `ar_EG.json`: The generated output file containing extracted holiday names.

##  Future Updates
- [ ] Add support for dynamic date calculation (Lunar calendar/Hijri holidays).
- [ ] Implement a CLI (Command Line Interface) for batch processing multiple locales.
- [ ] Integrate automated testing to verify JSON schema.

---
*Developed as part of the GSoC 2026 application process.*
