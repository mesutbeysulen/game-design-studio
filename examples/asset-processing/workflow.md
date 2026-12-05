# Reproduce the asset workflow

From plugin root:

```sh
python3 scripts/gds.py validate examples/asset-processing
python3 scripts/assets.py compare examples/asset-processing/source/frame0.png examples/asset-processing/source/frame1.png
python3 scripts/assets.py preview examples/asset-processing/source/frame0.png examples/asset-processing/source/frame1.png --out /tmp/gds-frames.html
python3 scripts/gds.py cache examples/asset-processing examples/asset-processing/generation-spec.json check
```

Do not submit the demonstration generation spec to a provider. The report and preview are asset QA evidence only, not gameplay screenshots.
