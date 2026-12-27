# ContactScout Community

Find role mailboxes and contact-page paths in locally saved business webpages. Review results offline without a hosted service.

[![Tests](https://github.com/Cyberstorm007/contactscout-community/actions/workflows/tests.yml/badge.svg)](https://github.com/Cyberstorm007/contactscout-community/actions/workflows/tests.yml)

## Run the offline example

Use Python 3.11 or newer. All dependencies are in the standard library. Download and extract the source or use Git.

```sh
git clone https://github.com/Cyberstorm007/contactscout-community.git
cd contactscout-community
python3 scout.py example.org example.html
python3 -m unittest -v
```

Compare the output with [report.json](report.json). Run `python3 scout.py --help` for all commands.

## Scan more than one page

```sh
python3 scout.py example.org example.html example.html
printf 'sales@example.org\n' > local-exclusions.txt
python3 scout.py example.org example.html --exclude local-exclusions.txt
```

Supply a bare ASCII domain and UTF-8 HTML files you are permitted to use. Each result lists 1-based source file positions. The example resolves an encoded address, skips the named mailbox and removes query parameters from the contact link.

The allowlist in scout.py accepts common team aliases at the exact requested domain. Only a few top-level contact paths are recognized. Relative links are resolved against the site root. JavaScript is never executed. The parser cannot verify ownership, consent or deliverability. Review matches before use.

The optional exclusion file takes one address, path or whole domain per line. Keep real exports, source pages and exclusions outside the repository. No requests, email delivery or address guessing.

## Development

Extend contact path matching to localized pages with a fixture that rejects off-domain redirects. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Released under the [MIT license](LICENSE).


## Localized pages and summary reports

The scanner also recognizes a single two-letter locale or language-region prefix such as /en/contact and /pt-BR/support. Paths retain their original case in output. Suppression matches regardless of case. Use `python3 scout.py example.org example.html --counts-only` for totals without addresses or paths.
