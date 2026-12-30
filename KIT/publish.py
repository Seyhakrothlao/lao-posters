"""python3 KIT/publish.py poster.png caption.txt yyyy-mm-dd-brand [--confirmed]
python3 KIT/publish.py --remove yyyy-mm-dd-brand"""
import datetime, hashlib, json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); READY = os.path.join(os.path.dirname(HERE), "READY"); INDEX = os.path.join(READY, "index.json")
index = json.load(open(INDEX, encoding="utf-8"))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
pid = args[-1]
assert re.fullmatch(r"\d{4}-\d\d-\d\d-[a-z0-9-]+", pid) and len(pid) <= 40, "name must look like 2027-01-11-prada"
index["posters"] = [p for p in index["posters"] if p["id"] != pid]
if "--remove" in sys.argv:
    index["removed"] = sorted({*index["removed"], pid}); shutil.rmtree(os.path.join(READY, pid), ignore_errors=True)
else:
    assert pid not in index["removed"], "that name was removed before: use a new name"
    out = os.path.join(READY, pid)
    subprocess.run([sys.executable, os.path.join(HERE, "export.py"), args[0], args[1], out], check=True)
    os.remove(os.path.join(out, "done.txt"))
    v = hashlib.sha256(b"".join(open(os.path.join(out, n), "rb").read() for n in sorted(os.listdir(out)))).hexdigest()[:16]
    index["posters"].append({"id": pid, "v": v, **({"date": pid[:10]} if "--confirmed" in sys.argv else {})})
index["posters"].sort(key=lambda p: p["id"])
old = (datetime.date.today() - datetime.timedelta(days=30)).isoformat()  # tidy up month-old posters
for p in [p for p in index["posters"] if p["id"][:10] < old]:
    shutil.rmtree(os.path.join(READY, p["id"]), ignore_errors=True)
index["posters"] = [p for p in index["posters"] if p["id"][:10] >= old]; index["removed"] = [i for i in index["removed"] if i[:10] >= old]
json.dump(index, open(INDEX, "w", encoding="utf-8"), indent=1); print("in the line-up:", [p["id"] for p in index["posters"]])
