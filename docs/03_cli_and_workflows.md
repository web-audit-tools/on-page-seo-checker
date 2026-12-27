# CLI reference, dataset schemas, and workflows

Technical documentation for `on-page-seo-checker` (`tools/html_seo_audit.py` and `data/`).

## Running `html_seo_audit.py`

```bash
python3 tools/html_seo_audit.py examples/sample_page.html
```

Options:
- `html_file`: Positional or optional input argument

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_cms_business_checklists.csv` (45 rows): `cms, business_type, cms_quirk, priority_schema, critical_check`
- `data/02_seo_issues.csv` (40 rows): `issue_name, severity, quick_fix`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [SEO Checker & Site Analyzer](https://chromewebstore.google.com/detail/bbgolfhloahnoeokgbhfopoeggmehdbi?utm_source=github&utm_medium=docs&utm_campaign=on-page-seo-checker) from the Chrome Web Store.