# Nix ecosystem

Status: proposed, independently scored

Study the Nix language, reproducible builds and the wider ecosystem. NixOS and Home Manager are application areas. Nix can also run on other Linux distributions.

## Competencies

- Expressions, laziness, functions, attribute sets and evaluation
- Derivations, the store, build inputs, outputs and caching
- Flakes, inputs, lock files and development environments
- Modules, options, composition and overlays
- NixOS, Home Manager, packaging and troubleshooting

## Study sequence

Use nix.dev tutorials and the Nix reference manual. Build a derivation and development shell. Study flakes and locking, then compose modules with Home Manager or NixOS. Practice packaging and diagnosing evaluation and build failures in an isolated environment.

## Milestones

1. Evaluate expressions and explain lazy evaluation.
2. Create a derivation with explicit inputs and inspect its output.
3. Expose a development shell and package through a flake with locked inputs.
4. Compose module options and diagnose evaluation conflicts.
5. Build a Home Manager or NixOS test configuration and investigate a failure.
6. Complete [C27 Reproducible Nix project](../campaigns/C27-nix.md).

## Resources

The [resource directory](language-resources.md) links nix.dev, the Nix reference manual, NixOS manual and Home Manager manual. Record versions with exercises.

## Reading

Use B069 in the [book catalog](../reading/books.md) as a community guide, alongside the official Nix manuals.
