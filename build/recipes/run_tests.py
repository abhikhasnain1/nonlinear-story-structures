import json, os, subprocess, sys, shutil, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, ".work")  # tools and snippets live here (git-ignored)
spec = importlib.util.spec_from_file_location("recipes_src", os.path.join(HERE, "recipes_src.py"))
src = importlib.util.module_from_spec(spec); spec.loader.exec_module(src)

snip = os.path.join(BASE, "snippets")
shutil.rmtree(snip, ignore_errors=True); os.makedirs(snip)
for r in src.R:
    open(os.path.join(snip, r["id"] + ".ink"), "w", encoding="utf-8").write(r["code"]["ink"])

# ink
out = subprocess.run(["node", os.path.join(HERE, "ink_test.js"), os.path.join(BASE, "inkpkg"), snip],
                     capture_output=True, text=True, encoding="utf-8")
if out.returncode != 0:
    print(out.stderr); sys.exit(1)
ink = json.loads(out.stdout)

# ChoiceScript: one game folder per recipe, run quicktest from the clone folder
csroot = os.path.join(BASE, "cs", "choicescript")
cs = {}
for r in src.R:
    game = "t_" + r["id"].replace("-", "_")
    gdir = os.path.join(csroot, "web", game, "scenes")
    shutil.rmtree(os.path.join(csroot, "web", game), ignore_errors=True)
    os.makedirs(gdir)
    header = "*title Recipe test\n*author Field Guide\n*scene_list\n  startup\n\n"
    open(os.path.join(gdir, "startup.txt"), "w", encoding="utf-8").write(header + r["code"]["choicescript"])
    p = subprocess.run(["node", "quicktest.js", game], cwd=csroot, capture_output=True, text=True, encoding="utf-8", timeout=120)
    text = (p.stdout + p.stderr).strip()
    ok = p.returncode == 0 and "QUICKTEST PASSED" in text
    cs[r["id"]] = {"passed": ok, "out": text[-600:]}
    shutil.rmtree(os.path.join(csroot, "web", game), ignore_errors=True)

res = {"ink": ink, "choicescript": cs}
json.dump(res, open(os.path.join(BASE, "test_results.json"), "w", encoding="utf-8"), indent=1)
for r in src.R:
    i = ink[r["id"]]; c = cs[r["id"]]
    print(f'{r["id"]:28} ink:{"OK " if i["compiled"] and not i["errors"] else "FAIL"} runs={i["runs"]} ends={i["endings"]} warn={len(i["warnings"])}  cs:{"OK" if c["passed"] else "FAIL"}')
    if i["errors"] or i["warnings"]: print("   ink:", i["errors"], i["warnings"])
    if not c["passed"]: print("   cs:", c["out"])
