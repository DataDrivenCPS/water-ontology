# Notes for coding agents

Edit source ontology modules in `ontology/`; never edit `build/`. See
`CONTRIBUTING.md` for module layout, URI/deprecation rules, and release steps.

## Dependencies, inference, and validation (OntoEnv + Shifty)

Use `uv` for all commands. OntoEnv (`.ontoenv/`, offline by default) resolves
`owl:imports` across `ontology/` and `libraries/` (ASHRAE 223P, QUDT, SHACL).

```sh
make build-ontology             # updates .ontoenv and compiles build/watr*.ttl
make test                       # compiles ontology and runs pytest suite
uv run ontoenv update           # refresh .ontoenv after adding/re-pointing modules
uv run ontoenv closure https://watermetadata.org/ontology/watr /tmp/watr-closure.ttl
uv run shifty infer --shapes /tmp/watr-closure.ttl --data examples/a2o-train.ttl
uv run shifty validate --shapes /tmp/watr-closure.ttl --data examples/a2o-train.ttl --minimum-severity warning
```

In Python, resolve imports with `OntoEnv.connect(".", read_only=True)` and run
`shifty.infer` / `shifty.validate` (see `docs/lifecycle/quickstart.md` and
`docs/lifecycle/inference-and-validation.md`).

## Documentation (`docs/`)

Docs follow the progressive, example-driven style of
[docs.brickschema.org](https://docs.brickschema.org/):

- `docs/model/` — Core data model, simple to complex.
- `docs/lifecycle/` — Authoring, inference/validation, querying, extending.
- `docs/patterns/` — Worked modeling patterns backed by `examples/`.
- `docs/reference/` — Generated vocabulary docs (do not hand-edit).

Preferences:
- Motivate concepts first, start with minimal Turtle and build up, and define
  terms when first used.
- Ground every claim in `ontology/`; do not state rules the shapes do not
  enforce.
- Keep SHACL shape internals and S223 workarounds in
  `docs/lifecycle/inference-and-validation.md`, and contributor/release
  instructions in `CONTRIBUTING.md`. Never commit PR logs, checklists, or
  deferred-feature backlogs into `docs/`.

After ontology or doc edits:

```sh
make reference-docs             # regenerate docs/reference/ and template pages
make local-docs                 # build Jupyter Book HTML + llms.txt
```
