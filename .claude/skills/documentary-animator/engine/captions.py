"""Small burned-in captions (owner: "add small captions") + an .srt file for YouTube closed captions.
Bottom centre, Barlow SemiBold, white with a dark outline, the word being spoken in gold, <= 7 words per chunk.
Lines shown as typed text cards are skipped (the words are already on screen). Word timing is spread over each
voice clip by character count (no extra model needed); good enough for small captions."""
import re
from engine.core import W, H, GOLD, WHITE, F_LABEL2
from engine.kit import ink, fp, mw, ds
import skia

MAXW, SIZE, Y = 7, 50, 1045

def chunks(tl):
    out = []                                                # [(t0, t1, [(word, w0, w1), ...])]
    caption_cards = getattr(tl, 'caption_cards', ())
    minimum = getattr(tl, 'min_caption_seconds', 0)
    for line_index, l in enumerate(tl.lines):
        if (l.get('card') and l['id'] not in caption_cards) or l['id'] not in tl.clips: continue
        t0, d = tl.cues[l['id']]; words = l['text'].split()
        if not words: continue
        weights = [len(w) + 1 for w in words]; tot = sum(weights); acc = 0.0; timed = []
        for w, wt in zip(words, weights):
            a = t0 + d * acc / tot; acc += wt; timed.append((w, a, t0 + d * acc / tot))
        cur = []; groups = []
        for i, item in enumerate(timed):
            cur.append(item)
            brk = len(cur) >= MAXW or re.search(r'[.!?;:]$', item[0]) or (re.search(r',$', item[0]) and len(cur) >= 4)
            if brk or i == len(timed) - 1:
                groups.append(cur)
                cur = []
        if minimum:
            for prev, group in zip(groups, groups[1:]):
                while (len(prev) > 1 and len(group) < MAXW and group[-1][2] - group[0][1] < minimum
                       and prev[-2][2] - prev[0][1] >= minimum and not re.search(r'[.!?;:]$', prev[-1][0])):
                    group.insert(0, prev.pop())
        for i, group in enumerate(groups):
            stop = group[-1][2] + .15
            if minimum:
                if i + 1 < len(groups):
                    stop = groups[i + 1][0][1]
                else:
                    boundary = tl.start(tl.lines[line_index + 1]['id']) if line_index + 1 < len(tl.lines) else tl.total
                    stop = min(boundary, max(stop, group[0][1] + minimum))
            out.append((group[0][1], stop, group))
    return out

class Captions:
    def __init__(self, tl): self.ch = chunks(tl); self.font = skia.Font(F_LABEL2, SIZE)
    def draw(self, c, t, y=None):
        y = y or Y
        for t0, t1, words in self.ch:
            if t0 <= t < t1: break
        else: return
        f = self.font; sp = f.measureText(' '); ws = [mw(f, w) for w, _, _ in words]; total = sum(ws) + sp * (len(ws) - 1)
        x = W / 2 - total / 2
        for (w, a, b), wd in zip(words, ws):
            col = GOLD if a <= t < b else WHITE
            ds(c, w, x, y, f, ink(9, (10, 17, 36))); ds(c, w, x, y, f, fp(col)); x += wd + sp

def srt(tl, path):
    def ts(value):
        seconds, ms = divmod(round(value * 1000), 1000)
        minutes, seconds = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        return f'{hours:02d}:{minutes:02d}:{seconds:02d},{ms:03d}'
    lines = []
    for i, (t0, t1, words) in enumerate(chunks(tl), 1): lines += [str(i), f'{ts(t0)} --> {ts(t1)}', ' '.join(w for w, _, _ in words), '']
    open(path, 'w', encoding='utf-8').write('\n'.join(lines)); return path
