from pathlib import Path
import csv
import hashlib
import json
import re
import shutil
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
VARIANTS = ['frozen_whole', 'whole_lora', 'peri_lora', 'fixed_fusion', 'gated_fusion']
LABELS = ['Frozen + projection', 'Whole LoRA', 'Periocular LoRA', 'Fixed fusion', 'Learned gating']
COLORS = ['0072B2', 'E69F00', '009E73', 'D55E00', 'CC79A7']
summary = json.loads((ROOT / 'results/cpu_clean/RESULTS_SUMMARY.json').read_text())
audit = []


def fmt(value):
    return format(float(value), '.17g')


def scores(variant, condition):
    path = ROOT / f'results/cpu_clean/evaluation/seed42_{variant}/{condition}_raw_scores.csv'
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    return (np.array([int(r['label']) for r in rows]),
            np.array([float(r['score']) for r in rows]), path)


def coords(x, y):
    return '\n'.join(f'({fmt(a)},{fmt(b)})' for a, b in zip(x, y))


def axis_start(options):
    return ('\\begin{tikzpicture}\n\\begin{axis}[\n'
            'width=\\columnwidth,height=0.76\\columnwidth,\n'
            'font=\\scriptsize,label style={font=\\scriptsize},\n'
            'tick label style={font=\\scriptsize},title style={font=\\scriptsize},\n'
            'legend style={font=\\tiny,draw=black!30,fill=white,inner sep=2pt},\n'
            'grid=major,grid style={black!12},\n' + options + '\n]\n')


END = '\\end{axis}\n\\end{tikzpicture}'
figures = {}
for condition, name, title in [
    ('test_masked', 'fig_rof_masked_roc', 'Duplicate-excluded ROF masked; seed 42'),
    ('test_sunglasses', 'fig_rof_sunglasses_roc', 'Duplicate-excluded ROF sunglasses; seed 42'),
    ('mfr2', 'fig_mfr2_roc', 'Known-overlap-excluded MFR2; seed 42'),
]:
    curves = []
    for i, variant in enumerate(VARIANTS):
        y, s, path = scores(variant, condition)
        # Same stable, tied-score ROC calculation as the archived generator.
        order = np.argsort(-s, kind='stable')
        sy, ss = y[order], s[order]
        ends = np.r_[np.flatnonzero(np.diff(ss) != 0), len(ss) - 1]
        f = np.r_[0, np.cumsum(1-sy)[ends] / sum(1-sy)]
        t = np.r_[0, np.cumsum(sy)[ends] / sum(sy)]
        # Independent threshold-search ROC and pair-ranking AUC checks.
        positives, negatives = np.sort(s[y == 1]), np.sort(s[y == 0])
        thresholds = np.unique(s)[::-1]
        rf = np.r_[0, (len(negatives)-np.searchsorted(negatives, thresholds, side='left'))/len(negatives)]
        rt = np.r_[0, (len(positives)-np.searchsorted(positives, thresholds, side='left'))/len(positives)]
        np.testing.assert_allclose(f, rf, atol=1e-14)
        np.testing.assert_allclose(t, rt, atol=1e-14)
        auc = float(np.sum(np.diff(f) * (t[1:] + t[:-1]) / 2))
        below = np.searchsorted(negatives, positives, side='left')
        ties = np.searchsorted(negatives, positives, side='right') - below
        independent_auc = float(np.sum(below + 0.5*ties)/(len(positives)*len(negatives)))
        assert abs(auc - independent_auc) < 1e-12
        f, t = f[f > 0], t[f > 0]
        # Expand Matplotlib's where='post' staircase exactly, then remove
        # only interior collinear vertices. No sampling or smoothing.
        vertices = [(float(f[0]), float(t[0]))]
        for j in range(1, len(f)):
            vertices.extend([(float(f[j]), float(t[j-1])), (float(f[j]), float(t[j]))])
        simple = []
        for point in vertices:
            if simple and point == simple[-1]:
                continue
            while len(simple) >= 2 and (
                simple[-2][0] == simple[-1][0] == point[0]
                or simple[-2][1] == simple[-1][1] == point[1]
            ):
                simple.pop()
            simple.append(point)
        # Independently verify that every original staircase vertex lies
        # on the simplified path, in order.
        segment = 0
        for vx, vy in vertices:
            while segment < len(simple)-2:
                a, b = simple[segment], simple[segment+1]
                if (min(a[0],b[0]) <= vx <= max(a[0],b[0]) and
                    min(a[1],b[1]) <= vy <= max(a[1],b[1])):
                    break
                segment += 1
            a, b = simple[segment], simple[segment+1]
            assert min(a[0],b[0]) <= vx <= max(a[0],b[0])
            assert min(a[1],b[1]) <= vy <= max(a[1],b[1])
        curves.append('\\addplot[draw=plotcolor%d,line width=0.65pt,no marks] coordinates {\n%s\n};\n'
                      '\\addlegendentry{%s (%.3f)}\n' % (i, coords(*zip(*simple)), LABELS[i], auc))
        audit.append({'figure': name, 'variant': variant, 'auc': auc,
                      'raw_score_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                      'original_positive_far_points': len(f), 'exact_staircase_vertices': len(simple)})
    neg = int(sum(y == 0))
    figures[name] = axis_start(
        f'title={{{title}}},xmode=log,xmin={fmt(1/neg)},xmax=1,ymin=0,ymax=1.01,\n'
        'xlabel={Empirical false acceptance rate},ylabel={True acceptance rate},\n'
        'legend pos=south east') + ''.join(curves) + END

conditions = ['test_masked', 'test_sunglasses', 'test_neutral', 'mfr2', 'rmfrd']
parts = [axis_start(
    'ylabel={ROC-AUC (mean and seed SD)},ymin=0.65,ymax=0.99,xmin=-0.5,xmax=4.5,\n'
    'xtick={0,1,2,3,4},\n'
    'xticklabels={{\\shortstack{ROF\\\\masked}},{\\shortstack{ROF\\\\sunglasses}},'
    '{\\shortstack{ROF\\\\neutral}},{\\shortstack{MFR2\\\\retained}},'
    '{\\shortstack{RMFRD\\\\exploratory}}},\n'
    'xmajorgrids=false,legend pos=south west,legend columns=2')]
for i, variant in enumerate(VARIANTS):
    rows = [next(r for r in summary['summary'] if r['condition'] == c and r['variant'] == variant)
            for c in conditions]
    data = '\n'.join(f'{fmt(j+(i-2)*.1)} {fmt(r["auc_mean"])} {fmt(r["auc_seed_sd"])}'
                     for j, r in enumerate(rows))
    parts.append('\\addplot[only marks,mark=*,mark size=1.6pt,color=plotcolor%d,\n'
                 'error bars/.cd,y dir=both,y explicit,error bar style={line width=0.5pt}]\n'
                 'table[x index=0,y index=1,y error index=2,row sep=\\\\]{\n' % i)
    parts.append('\\\\\n'.join(data.splitlines()) + '\\\\\n};\n'
                 '\\addlegendentry{' + LABELS[i] + '}\n')
    audit.append({'figure':'fig_auc_cross_dataset','variant':variant,
                  'means':[r['auc_mean'] for r in rows], 'seed_sd':[r['auc_seed_sd'] for r in rows]})
figures['fig_auc_cross_dataset'] = ''.join(parts) + END

y, s, path = scores('gated_fusion', 'test_masked')
bins = np.linspace(s.min(), s.max(), 26)
parts = [axis_start('title={ROF masked},\n'
                    'xlabel={Cosine score},ylabel={Within-class density},ymin=0,\n'
                    f'xmin={fmt(bins[0])},xmax={fmt(bins[-1])},legend pos=north west')]
for cls, label, color in [(0, 'Impostor', 3), (1, 'Genuine', 2)]:
    heights, _ = np.histogram(s[y == cls], bins=bins, density=True)
    assert abs(float(np.sum(heights*np.diff(bins))) - 1) < 1e-12
    parts.append('\\addplot[ybar interval,area legend,fill=plotcolor%d,fill opacity=0.5,draw=none] coordinates {\n%s\n};\n'
                 '\\addlegendentry{%s (n=%d)}\n' %
                 (color, coords(bins, np.r_[heights, 0]), label, sum(y == cls)))
    audit.append({'figure':'fig_rof_masked_scores','class':label,'bins':bins.tolist(),
                  'density':heights.tolist(),'count':int(sum(y==cls))})
figures['fig_rof_masked_scores'] = ''.join(parts) + END


def main():
    import argparse
    parser=argparse.ArgumentParser(description='Recreate the five inline PGFPlots graphs from archived scores.')
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    names=['fig_rof_masked_roc','fig_rof_sunglasses_roc','fig_mfr2_roc','fig_auc_cross_dataset','fig_rof_masked_scores']
    for folder in ['submission_ieee','submission_arxiv']:
        path=ROOT/folder/'main.tex'
        text=path.read_text(encoding='utf-8')
        plots=re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',text,re.S)
        assert len(plots)==len(names)==5
        for old,name in zip(plots,names):
            if args.check:assert old==figures[name],(folder,name)
            else:text=text.replace(old,figures[name],1)
        if not args.check:path.write_text(text,encoding='utf-8',newline='\n')
    if not args.check:
        (ROOT/'document/INLINE_FIGURE_AUDIT.json').write_text(json.dumps({
            'date':'2026-11-29','status':'passed','external_main_figure_files':0,
            'roc_conversion':'Exact post-step paths; only interior collinear vertices removed.',
            'figure_tex_sha256':{name:hashlib.sha256(value.encode()).hexdigest() for name,value in figures.items()},
            'plots':audit},indent=2)+'\n',encoding='utf-8')
    print('Inline figure data and both venue sources: ALL CHECKS PASSED')

if __name__=='__main__':main()
