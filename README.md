# anduril-lattice-barksdale-scenario

## Status & recognition (factual)

> Independent Polybolos Institute sample (not an Anduril product).  
> OASW(SO/LIC) Jul 2026 **Selected** (technically meritorious; under evaluation/consideration).  
> AFRL Apr 2026: RQ portfolio share (Col Rondeau) + Control Science Center exchange (Weintraub; “state of the art” / partnership / SBIR language in correspondence). Attributed dialogue.  
> TRL 5 Decision-C2 lineage · Lattice sandbox / interop sample · Inquiries: mark.brown@polybolos.org · CAGE 1AVY9 · UEI RUSHH9B2UQV3

Scripted **COP vignette** for Anduril Lattice Sandboxes: synthetic tracks
near Barksdale AFB (public geography) published as World Model entities.

Door / interoperability demo only. **Independent sample - not an Anduril product.**
Built by [Polybolos Institute](https://www.polybolos.org).

## FAQ (read first)

### Where is the shoot-down? Where are effectors destroying threats?

**Engagement authority stays sealed.** This pack is **interoperability / COP
inject only**. It puts tracks on the Lattice map. It does **not** authorize,
task effectors, compute intercepts, or mark threats destroyed.

If you need a kill chain, that lives in a private engagement stack, not in
this public door kit.

### Is this a real Barksdale operation?

No. Coordinates are approximate **public** reference points for a demo COP
picture. No real unit tracks, no classified data, no live mission traffic.

## What you get

| Piece | Role |
|-------|------|
| `entities/*.json` | Synthetic AIR tracks (friendly + unknown) |
| `python -m scenario` | PUT them into mock or live Lattice |
| README FAQ | Pre-answers shoot-down / C2 questions |

## What you do not get

- AUTHORIZE / ROE / Apollonius / Pk  
- Effector tasking or “destroyed” outcomes  
- HOTL / Core / ThreatObject / Belarx  

## Run

```powershell
# mock (sibling anduril-mock-lattice)
python -m scenario --target mock --pretty

# live Sandboxes (LATTICE_* env)
python -m scenario --target live --pretty
python -m scenario --auth-only --target live
```

Open Lattice Entity Explorer / map after publish to see the COP picture.

## Test

```bash
pip install -r requirements-dev.txt
pytest -q
```

## Related doors

- [anduril-lattice-hgv-scenario](https://github.com/Polybolos-Institute/anduril-lattice-hgv-scenario)
- [anduril-lattice-entity-fixtures](https://github.com/Polybolos-Institute/anduril-lattice-entity-fixtures)
- [anduril-lattice-publish-soak](https://github.com/Polybolos-Institute/anduril-lattice-publish-soak)
- [anduril-mock-lattice](https://github.com/Polybolos-Institute/anduril-mock-lattice)
- [anduril-lattice-sandbox-dx](https://github.com/Polybolos-Institute/anduril-lattice-sandbox-dx)


## License

MIT - see [LICENSE](LICENSE).

## Contact

This repository is the open foundation (MIT).

Polybolos Institute also maintains a proprietary catalog of additional capabilities that are not published here. Contact us to discuss production deployment and commercial licensing.

mark.brown@polybolos.org · https://www.polybolos.org
