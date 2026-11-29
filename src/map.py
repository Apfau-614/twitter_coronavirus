import zipfile, json, sys
import itertools
import os
from collections import Counter
from collections import defaultdict

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("--numdp", type=int)
args = parser.parse_args()

# load from file
with open('./hashtags') as f:
    hashtags = [line.strip() for line in f if line.strip()]

lang_counter = defaultdict(lambda: Counter())

print(f"args.filename={args.filename}")

with zipfile.ZipFile(args.filename) as z:
    for name in z.namelist():
        print('name=', name)
        with z.open(name) as f:
            for i, line in itertools.islice(enumerate(f), args.numdp):
                #print(f"i={i}")
                data = json.loads(line)
                text = data['text'].lower()
                #print(f"text={text}")
                lang = data['lang']
                for hashtag in hashtags:
                    if hashtag in text:
                       lang_counter[hashtag][lang] += 1

with open(os.path.basename(args.filename) + ".json", "w") as out:
    json.dump({tag: dict(c) for tag, c in lang_counter.items()}, out)
