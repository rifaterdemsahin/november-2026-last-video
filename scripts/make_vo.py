"""Generate one Kokoro voiceover WAV per scene from scripts/vo.json, then write assets/vo.durations.json."""
import json, os, pathlib, subprocess
root = pathlib.Path(__file__).resolve().parent.parent
cli = os.path.expanduser("~/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
env = dict(os.environ, HYPERFRAMES_PYTHON=os.path.expanduser("~/.venvs/kokoro/bin/python"))
out = {}
for s in json.load(open(root / "scripts/vo.json")):
    wav = root / "assets" / f"vo-{s['id'][1:]}.wav"
    r = subprocess.run(["node", cli, "tts", s["text"], "-v", "bm_george", "-s", "1.0", "-o", str(wav), "--json"],
                       cwd=root, env=env, capture_output=True, text=True)
    j = json.loads(r.stdout.strip().splitlines()[-1])
    out[s["id"]] = round(j["durationSeconds"], 2)
    print(s["id"], out[s["id"]])
json.dump(out, open(root / "assets/vo.durations.json", "w"), indent=1)
print("total", round(sum(out.values()), 1))
