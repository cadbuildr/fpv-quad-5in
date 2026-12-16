# The project site

`index.html` is the page at https://cadbuildr--fpv-quad-5in.cadbuildr.io. Its
Models section reads `cadbuildr/manifest.json`, which `cadbuildr artifact
build` (cadbuildr-cli 0.3.1, IronStream kernel) writes from the views.

There is no CI build yet: cadbuildr-robotics and cadbuildr-fluids are private
Forgejo libraries that a GitHub runner cannot install
(cadbuildr/monorepo#2277). Until then, rebuild from a checkout where
`pip install -e .` works:

```bash
uv tool install "cadbuildr-cli[mcp]==0.3.1" && cadbuildr mcp --install-browser
rm -rf build/site && cp -R site build/site && cp -R images build/site/
cadbuildr artifact build views/quad.py views/frame_kit.py --no-step -o build/site/cadbuildr --python .venv/bin/python
```

`--no-step`: the quad's STEP is 20 MB and the site host takes files up to
10 MB (cadbuildr/monorepo#2272). Then push `build/site` to the `gh-pages` branch and republish the site.
