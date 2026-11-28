"""youtube.json (title, description with chapters, tags) from scenes.json. Edit TITLE / LINKS here."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
TITLE = "The 4 New Rules of the AI Economy"
LINKS = {"Delivery Pilot (Skool community, free for students)": "https://deliverypilot.net"}
sc = json.load(open(root / "scenes.json"))
keep = ["s01", "s02i", "s03", "s06", "s07", "s09", "s12", "s13", "s14", "s15", "s16", "s17"]
mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
ch = [f"{mmss(s['start'])} {s['label'].split(' · ', 1)[1]}" for s in sc["scenes"] if s["id"] in keep]
ch[0] = "0:00 " + ch[0].split(" ", 1)[1]
desc = f"""If you're not wealthy today, the odds are you never will be. In 1947, $65 of every $100 an American company earned went to the people doing the work. Today it's $53, the lowest ever recorded. AI didn't start this, but it's finishing the old deal. Here are the four new rules of the AI economy, with the data behind each one.

I'm Rifat Erdem Sahin, based in the UK and working at IBM (views are my own). I help people build and fix AI systems so they can adapt to the new economy.

🧑‍✈️ Train as a Delivery Pilot: join our community on Skool. Students are free at our Eventbrite meetups and in the community.
""" + "\n".join(f"👉 {k}: {v}" for k, v in LINKS.items()) + f"""

Which rule are you focusing on this year? Tell me in the comments.

⏱️ Chapters
""" + "\n".join(ch) + """

📚 Sources: being verified; full list coming in this description.

AI disclosure: narration voice, music, sound effects and some imagery were generated with AI tools.

#AI #FutureOfWork #DeliveryPilot"""
tags = ["AI economy", "future of work", "AI jobs", "labour share", "Delivery Pilot", "AI careers", "Lovable", "Base44", "outcome-based pricing", "IBM", "UK"]
(root / "youtube.json").write_text(json.dumps({"title": TITLE, "description": desc, "tags": tags, "categoryId": "27",
    "thumbnail": "renders/thumb-a.png", "captions": "captions/en.srt"}, indent=1, ensure_ascii=False))
print("youtube.json", len(desc), "chars,", len(ch), "chapters")
