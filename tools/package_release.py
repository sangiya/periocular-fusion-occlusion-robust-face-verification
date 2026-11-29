"""Package the source code, frozen protocols and recorded results."""
from pathlib import Path
import argparse,hashlib,json,re,zipfile

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def zip_bytes(path,items):
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(items.items()):
            info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
            info.create_system=3;info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(path) as z:assert z.testzip() is None

def payloads(root):
    result={}
    for path in sorted(root.rglob('*')):
        rel=path.relative_to(root)
        if rel.parts[0] not in {'code','configs','manifests','reproduction','results','tools','.github','.gitattributes','.gitignore','CITATION.cff','ENVIRONMENT.md','LICENSE','README.md','WINDOWS_REPRODUCTION_GUIDE.md','run_seed_sweep.py'}:continue
        if not path.is_file() or any(p in {'.git','__pycache__','data','work','.venv','.pytest_cache'} for p in rel.parts):continue
        if rel.as_posix() in {'code/verify_final_documents.py','tools/audit_current_figures.py','tools/audit_paired_intervals.py','tools/draw_method_diagram.py','tools/inline_figures.py'}:continue
        if rel.as_posix() in {'RELEASE_MANIFEST.json','verify_output.txt','submission_ieee/main.pdf','submission_ieee/supplement.pdf','submission_arxiv/main.pdf'} or path.name.startswith('~$') or path.suffix in {'.log','.aux','.out','.pyc','.pt','.pth','.onnx'}:continue
        if rel.as_posix().startswith('reproduction/research_completion_2026-11-02/cpu_runs/tests/'):continue
        result[rel.as_posix()]=path.read_bytes()
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
    ap.add_argument('--output',type=Path)
    ap.add_argument('--check',action='store_true',help='Verify final manifest without writing')
    args=ap.parse_args();root=args.root.resolve()
    if args.check:
        data=payloads(root);manifest=json.loads((root/'RELEASE_MANIFEST.json').read_text())
        assert set(data)==set(manifest['files']),'Packaged membership changed'
        for name,contents in data.items():assert manifest['files'][name]=={'sha256':hashlib.sha256(contents).hexdigest(),'bytes':len(contents)},name
        print('Final release manifest: ALL CHECKS PASSED ('+str(len(data))+' files)');return
    archive=(args.output or root.parent/'publication_code_results.zip').resolve()
    if archive.is_relative_to(root):raise SystemExit('Release ZIP must be outside its input directory')
    data=payloads(root)
    manifest={'format':2,'note':'Source code, frozen protocols and current result files. Hashes cover every packaged file except this manifest; manuscripts and optional editorial/audit documents are excluded.','files':{name:{'sha256':hashlib.sha256(contents).hexdigest(),'bytes':len(contents)} for name,contents in data.items()}}
    (root/'RELEASE_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    data['RELEASE_MANIFEST.json']=(root/'RELEASE_MANIFEST.json').read_bytes();zip_bytes(archive,data)
    checksum=sha(archive);archive.with_suffix(archive.suffix+'.sha256').write_text(checksum+'  '+archive.name+'\n',encoding='ascii')
    print(json.dumps({'archive':str(archive),'sha256':checksum,'entries':len(data),'bytes':archive.stat().st_size},indent=2))
if __name__=='__main__':main()
