#!/usr/bin/env python

# This makes the file kvg-index.json which is used by the online
# KanjiVG viewer at https://kanjivg.tagaini.net/viewer.html.

if __name__ == "__main__":
	import json
	import os
	from collections import defaultdict
	from pathlib import Path

	from utils import listSvgFiles, open

	current_dir = Path(__file__).parent

	# The index we write to the file.
	index = defaultdict(list)

	files = sorted(
		listSvgFiles(str(current_dir / "kanji")),
		key=lambda sfi: os.path.basename(sfi.path),
	)
	for sfi in files:
		kanji = chr(int(sfi.id, 16))
		index[kanji].append(os.path.basename(sfi.path))

	with open(current_dir / "kvg-index.json", "w", encoding="utf-8") as f:
		json.dump(
			index,
			f,
			ensure_ascii=False,
			indent="\t",
			separators=(",", ":"),
		)
		f.write("\n")
