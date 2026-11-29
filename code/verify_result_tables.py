"""Check the numeric result tables against archived evaluation records."""
from pathlib import Path
import csv,json,re,statistics
from verify_results import SEEDS,VARIANTS,KEYS

TABLE_FILES={
 'checked1':'model_configurations','checked3':'rof_masked','checked4':'rof_sunglasses',
 'checked5':'rof_neutral','checked6':'mfr2','checked7':'rmfrd','checked8':'calibrated_gate',
 'checked9':'same_branch_controls','checked11':'aligned_sface','checked12':'paired_comparisons',
 'checked2':'parameters','checked10':'gate_weights','sfaceshared':'sface_preprocessing'}

def table_rows(root,label):
    with (root/'results/tables'/(TABLE_FILES[label]+'.csv')).open(encoding='utf-8',newline='') as f:
        rows=list(csv.reader(f))
    assert len(rows)>1 and all(len(row)==len(rows[0]) for row in rows)
    return [' & '.join(row) for row in rows[1:]]

def displayed(actual,text,context):
    places=len(text.partition('.')[2])
    assert abs(float(text)-actual)<=.5*10**(-places)+1e-11,(context,text,actual)

def verify_tables(root):
    main=supp=root
    assert len(list((root/'results/tables').glob('*.csv')))==13
    reports={(seed,v):json.loads((root/f'results/cpu_clean/evaluation/seed{seed}_{v}/EVALUATION_REPORT.json').read_text()) for seed in SEEDS for v in VARIANTS}
    cells=0
    for num,condition in zip(range(3,8),['test_masked','test_sunglasses','test_neutral','mfr2','rmfrd']):
        rows=table_rows(main,'checked'+str(num));assert len(rows)==5
        for row,v in zip(rows,VARIANTS):
            values=row.split(' & ')[1:];assert len(values)==4
            for field,cell in zip(KEYS,values):
                mean,sd=re.findall(r'\d+\.\d+',cell);nums=[reports[seed,v]['protocols'][condition]['metrics'][field] for seed in SEEDS]
                displayed(statistics.mean(nums),mean,(num,v,field,'mean'));displayed(statistics.stdev(nums),sd,(num,v,field,'SD'));cells+=2
    assert cells==200
    params=table_rows(supp,'checked2');assert len(params)==5
    for row,(total,trainable) in zip(params,[(87171072,590592),(87613440,1032960),(175226880,2065920),(175226880,2065920),(175424257,2263297)]):
        a,b,c=[s.strip().rstrip('\\') for s in row.split(' & ')[1:]];assert (int(a),int(b))==(total,trainable);displayed(100*trainable/total,c,'parameter fraction')
    for row,c in zip(table_rows(supp,'checked10'),['test_masked','test_sunglasses','test_neutral','mfr2','rmfrd']):
        for cell,seed in zip(row.split(' & ')[1:],SEEDS):
            mean,sd=re.findall(r'\d+\.\d+',cell);dist=reports[seed,'gated_fusion']['gate_controls'][c]['gate_distribution'];displayed(dist['mean'],mean,'gate mean');displayed(dist['sd'],sd,'gate SD')
    aligned=json.loads((root/'results/sface/BASELINE_REPORT.json').read_text());shared=json.loads((root/'results/shared_crop_sface/REPORT.json').read_text())
    rows=table_rows(supp,'sfaceshared');assert len(rows)==5
    for row,c in zip(rows,['test_masked','test_sunglasses','test_neutral','mfr2','rmfrd']):
        a,b,s,f=[v.strip().rstrip('\\') for v in row.split(' & ')[1:]]
        displayed(aligned['protocols'][c]['all_pairs_metrics']['auc'],a,'aligned SFace');assert int(b)==aligned['protocols'][c]['failed_pairs']
        displayed(shared['protocols'][c]['metrics']['auc'],s,'shared SFace');assert int(f)==shared['protocols'][c]['failed_pairs']
    return {'result_tables':13,'headline_mean_SD_cells':cells,'SFace_AUC_cells':10}
