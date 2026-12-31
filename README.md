# SecureShip

[![secret-scan](https://github.com/ArhinStein/secureship/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/ArhinStein/secureship/actions/workflows/secret-scan.yml)

A small Python app I used to practise Git and GitHub security. The weather data is fake. The point of the project is how secrets are handled, and what to do when one leaks.

## What it demonstrates

| Practice | Where to look |
| --- | --- |
| Keeping secrets out of code | [`config.py`](config.py), [`.env.example`](.env.example) |
| Scanning every commit for secrets | [`secret-scan.yml`](.github/workflows/secret-scan.yml) |
| Responding to a leaked key | [Incident report](docs/incident.md) |
| Requesting reviews from code owners | [`CODEOWNERS`](.github/CODEOWNERS) |
| Reporting vulnerabilities privately | [Security policy](SECURITY.md) |

## The leaked key exercise

A fake API key was committed so I could practise finding it, removing it and preventing it from happening again. The [incident report](docs/incident.md) covers the timeline and what I learned. The key never gave access to anything.

## Run it

You need Python 3.10 or later.

```bash
git clone https://github.com/ArhinStein/secureship.git
cd secureship
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

On Windows, activate the environment with `.venv\Scripts\activate` and use `copy` instead of `cp`.

Run the tests with `pip install pytest`, then `pytest`.
