# Maintaining the public edition

The repository serves [The Bounded Observer](https://thantiklermcirony.github.io/bounded-observer/). The existing Pages workflow runs on main. Use one reviewed commit for a presentation update. Keep original predictions, release history and failures available through [History](https://thantiklermcirony.github.io/bounded-observer/history.html).

## Change the source first

| Area | Source | Output |
|---|---|---|
| Front page and reading order | README.md, site/edition.py, site/navigation.py and site/edition.css | GitHub entrance and generated pages |
| Diagram and identity | site/media/draw.py, site/edition.py, site/media/moment.svg | Committed SVG and PNG assets |
| Claims and outcomes | registry/claims.json | docs/claims.md and searchable evidence |
| Theorems | Original Lean packages and separate proofs/echo/ and proofs/ida/ models | proofs/index.json, proof guides and searchable declarations |
| Applications | registry/branches.json and observatory/catalog.json | Observatory and branch routes |
| IDA | branches/ida/questions.json, site/ida.html, site/ida.js, site/ida.css, site/ida-return.html and branches/ida/ | Run **python branches/ida/verify.py --sync** before rebuilding. Check the PDF, figures, links and examples against the current research record. |
| AI and discovery | llms.txt, site/discovery.py and site/build_discovery.py | Canonical URLs, sharing cards, sitemap and current reading context |

Keep the paper archives in place. The [edition notes](docs/edition.md) link the dated corrections and previous snapshot. For a new mathematical release, follow [AGENTS.md](AGENTS.md) and the relevant manifest policy. Keep checksum receipts and private working material out of the public web export.

## Rebuild and check

Use Python 3.11+ and Node 20+ from the repository root. Regeneration writes the checked-in pages. Run it when their sources change. The proof directory indexes existing declarations without compiling the libraries.

~~~sh
python registry/validate_claims.py
python docs/link_theorems.py
python proofs/build_index.py
python site/build_evidence.py
python site/build_programme.py
python site/build_reading.py
python site/build_discovery.py
python site/verify.py
node site/bo.test.mjs
node --test site/ida.test.mjs site/ida-return.test.mjs
node --test site/search.test.mjs site/inside-core.test.mjs site/valley-world.test.mjs site/radiation-model.test.mjs
~~~

Run **python site/verify.py** alone for a read-only check of the saved edition. It checks the claim, branch, catalogue and proof records, the release inventories, generated pages, local targets, research example and static Lean audit lists. A changed atlas also needs site/build_evidence.py and a comparison with Git. Check the staged files, especially the dated results and any newly generated pages.

Use **python proofs/build_index.py --check --verify-echo --verify-ida** with the pinned Lean toolchain for the separate echo and IDA models. The three older proof libraries have their own workflows and dependency pins. See [verification receipts](proofs/receipts.md). A source check alone does not replay Lean proofs. The toolkit and IDA test jobs are defined in [.github/workflows/tests.yml](.github/workflows/tests.yml).

## Preview and deploy

Run **python -m http.server 8000 --bind 127.0.0.1 --directory site** and open [the local preview](http://127.0.0.1:8000/). Check the homepage, diagram, proof search, links between claims and proofs, the reading pages and mobile navigation. For an isolated rendering of what ships, use **python site/export.py ../observer-preview** with a fresh destination. This excludes generators and test scripts.

After the authorised push to main, review [Actions](https://github.com/thantiklermcirony/bounded-observer/actions). The [site workflow](.github/workflows/pages.yml) verifies and exports the presentation, while the tests and proof workflows run separately. A successful deployment alone establishes no proof status. If Pages needs setup, select GitHub Actions under Settings → Pages following [GitHub’s instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

To roll back a published change, use [git revert](https://git-scm.com/docs/git-revert) on the release commit and publish the resulting correction through normal review. Preserve the original commit history.
