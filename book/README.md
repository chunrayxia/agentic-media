# Agentic Book browser demo

[Download the offline reader](https://raw.githubusercontent.com/chunrayxia/agentic-media/main/book/Agentic-Book.zip) and open the extracted HTML file in a modern browser. Or serve the generated page from the repository root with `python -m http.server 8311 --directory docs` and visit http://localhost:8311/.

## Walk through a claim

1. Start with “Where does the time go?” Switch from General to Engineer and then Parent. The examples change while A027 and A028 stay linked.
2. Open A027 and select A028 to see how work arrangements qualify the original claim. In English, expand the Chinese source text for comparison.
3. Open **Evidence trail**. Compare higher workload targets with shorter working hours. Both records lead to the same simulated note. A028 has no independent evidence record.
4. Try “Who benefits?” or “What’s the source?” The field matches a small set of topics in English and Chinese. Unmatched questions receive a scope notice. Typed questions stay in this tab and disappear on reload.

This chapter is an illustration built from the [draft reference kit](../docs/reference-kit.md). It does not call DeepSeek or present the claims as verified findings. External GitHub links need internet access.

## Build and test

Run from the repository root with Python 3.12 and the dependencies in requirements.txt.

```sh
python -m scripts.build_book
python -m unittest discover -s tests -v
```

The builder compiles the kit for four audiences and two languages, runs the preview through the runtime checks and embeds the results in [the template](reader.html). The generated page is `docs/index.html`. The ZIP contains the same bytes. Edit the template and rebuild to keep both synchronized. The original cover is drawn with inline SVG.

For a browser smoke test, start the local server above. In a Node environment with Playwright and its Chromium browser installed, run `node book/smoke.cjs`. Set `CHROMIUM_PATH` to use a system browser or `BOOK_URL` to test a different deployment.

For GitHub Pages, use **Settings → Pages → Deploy from a branch**, select **main** and **/docs**, then save. The page embeds its content and needs no build service.
