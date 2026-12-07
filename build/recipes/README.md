# Code recipes

`recipes_src.py` holds every recipe snippet. `build_json.py` writes `build/extra/recipes.json` (pattern mapping,
notes and test status). `run_tests.py` compiles and runs the ink and ChoiceScript snippets.

To test, put the two tools in `build/recipes/.work/` (git-ignored):

```
cd build/recipes/.work
npm install --prefix inkpkg inkjs
git clone --depth 1 https://github.com/dfabulich/choicescript cs/choicescript
cd ../../..
python build/recipes/run_tests.py
python build/recipes/build_json.py
python build/assemble.py
```

Harlowe, SugarCube, Ren'Py and Yarn Spinner snippets are checked against their documentation, not run.
