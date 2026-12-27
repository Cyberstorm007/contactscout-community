# Contributing to ContactScout Community

Extend contact path matching to localized pages with a fixture that rejects off-domain redirects.

Start with a small synthetic input and the expected output. In a branch from main, write a failing unittest, make the change, then run `python3 -m unittest -v` and `python3 scout.py example.org example.html`. Update the example and report together if behavior changes.

Describe the old and new results in your pull request. Keep the offline example dependency-free. Never upload real records, local databases, access keys or raw service logs. Use fictional data in issue reports.
