import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--hashtags', nargs='+', required=True)
parser.add_argument('--input_folder', default='outputs')
parser.add_argument('--output_path', default='alternative_reduce.png')
parser.add_argument('--smooth', type=int, default=7, help='days in the moving average')
parser.add_argument('--log', action='store_true', help='use a log-scale y-axis')
args = parser.parse_args()

import os
import re
import glob
import json
import datetime
import sys
import logging
from collections import defaultdict

import logging
from collections import defaultdict
import numpy as np
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker

plt.rcParams['font.family'] = ['DejaVu Sans', 'Noto Sans CJK KR', 'NanumGothic', 'WenQuanYi Zen Hei']


hashtags = [h.lower() for h in args.hashtags]
daily = defaultdict(dict)
pattern = re.compile(r'geoTwitter(\d\d)-(\d\d)-(\d\d)')


for path in sorted(glob.glob(os.path.join(args.input_folder, '*.lang'))):
    m = pattern.search(os.path.basename(path))
    if not m:
        continue

    yy, mm, dd = map(int, m.groups())
    date = datetime.date(2000 + yy, mm, dd)

    with open(path) as f:
        counts = json.load(f)

    for hashtag in hashtags:
        daily[hashtag][date] = sum(counts.get(hashtag, {}).values())


all_dates = sorted({d for h in hashtags for d in daily[h]})
if not all_dates:
    sys.exit(f"no .lang files found in {args.input_folder}")

span = [all_dates[0] + datetime.timedelta(days=i)
        for i in range((all_dates[-1] - all_dates[0]).days + 1)]


def moving_average(ys, w):
    out = np.full(len(ys), np.nan)
    for i in range(len(ys)):
        if np.isnan(ys[i]):
            continue
        window = ys[max(0, i - w + 1):i + 1]
        out[i] = window[~np.isnan(window)].mean()
    return out


fig, ax = plt.subplots(figsize=(12, 6))
colors = plt.cm.tab10.colors

for i, hashtag in enumerate(hashtags):
    ys = np.array([daily[hashtag].get(d, np.nan) for d in span], dtype=float)
    color = colors[i % len(colors)]

    if np.nansum(ys) == 0:
        print(f"warning: {hashtag} never appears in {args.input_folder}")

    ax.plot(span, ys, color=color, alpha=0.25, linewidth=1)
    ax.plot(span, moving_average(ys, args.smooth), color=color, linewidth=2.5, label=hashtag)

    if np.nanmax(ys) > 0:
        peak = int(np.nanargmax(ys))
        ax.scatter(span[peak], ys[peak], color=color, zorder=3)
        ax.annotate(f'{ys[peak]:,.0f}', (span[peak], ys[peak]), textcoords='offset points',
                    xytext=(0, 8), ha='center', fontsize=8, color=color)


if args.log:
    ax.set_yscale('log', nonpositive='mask')

ax.set_xlabel(str(span[0].year))
ax.set_ylabel('tweets per day' + (' (log scale)' if args.log else ''))
ax.set_title(f'Daily tweets by hashtag\nfaint line = daily count, bold line = {args.smooth}-day average')

ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

ax.grid(axis='y', alpha=0.3)
for side in ('top', 'right'):
    ax.spines[side].set_visible(False)
ax.legend(frameon=False, loc='upper left')


fig.tight_layout()
fig.savefig(args.output_path, dpi=150)
print(f"saved {args.output_path}")
