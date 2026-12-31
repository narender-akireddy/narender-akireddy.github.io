# Narendar Akireddy — engineering portfolio

Public portfolio: https://narender-akireddy.github.io/

A responsive, dependency-free GitHub Pages site. The experience summaries describe client engagements at a non-confidential level, and the public learning projects are separate from professional work.

## Preview

```sh
python3 -m http.server 8000
```

Open http://localhost:8000. The site needs no build step, API key, backend, external fonts, or paid hosting.

## Checks

```sh
python3 -m unittest discover -s tests -v
```

The checks cover unique anchor IDs, navigation targets, local files, and expected public repository links. They do not replace visual browser or deployment verification.

## Content maintenance

- Update experience summaries only with approved, accurate public information.
- Add project links after reviewing the repository and its documented verification scope.
- Keep mock tests, local experiments, and actual production deployments distinct.
- Do not publish internal client code, screenshots, names, identifiers, personal data, or credentials.
- Add a verified public résumé and professional contact link only after the owner supplies or approves them.

The site is published through GitHub Pages when changes are merged into its configured publishing branch.
