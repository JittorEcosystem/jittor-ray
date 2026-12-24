"""Check executable-example discovery against the clean pinned upstream checkout."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess
from runtime import ROOT, verify_sources


NON_TASK_HELPERS = {
    'doc/source/serve/doc_code/fake_email_creator.py': 'Synthetic tutorial data generator',
    'rllib/examples/catalogs/custom_action_distribution.py': 'Imported catalog implementation',
    'rllib/examples/catalogs/mobilenet_v2_encoder.py': 'Imported encoder catalog',
    'rllib/examples/envs/greyscale_env.py': 'Environment wrapper implementation',
}


def discover(checkout, library):
    files=subprocess.check_output(['git','-C',str(checkout),'ls-files'],text=True).splitlines()
    paths=[]
    for path in files:
        if library=='ray' and path.startswith('doc/source/data/examples/') and path.endswith('.ipynb'):
            notebook=json.loads((checkout/path).read_text())
            if any(c.get('cell_type')=='code' and c.get('source') for c in notebook['cells']):paths.append(path)
            continue
        if not path.endswith('.py'):continue
        eligible=path.startswith('examples/') if library=='accelerate' else (('/examples/' in path and path.startswith(('python/ray/','rllib/'))) or path.startswith(('doc/source/serve/doc_code/','doc/source/data/doc_code/')))
        if not eligible:continue
        source=(checkout/path).read_text()
        if '__main__' in source:
            paths.append(path)
            continue
        # Documentation examples can execute at module scope or expose a bound
        # Serve application. Definition-only helpers and generated code are not tasks.
        if any(part in {'classes','models','utils','_docs'} for part in Path(path).parts):continue
        if path.endswith(('_pb2.py','_pb2_grpc.py','__init__.py','common.py')):continue
        if path in NON_TASK_HELPERS:continue
        tree=ast.parse(source)
        if any(isinstance(node,(ast.Expr,ast.Assign,ast.AnnAssign,ast.With,ast.For))
               and any(isinstance(part,ast.Call) for part in ast.walk(node))
               for node in tree.body):paths.append(path)
    return paths


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--checkout',required=True);p.add_argument('--update',action='store_true');a=p.parse_args();checkout=Path(a.checkout).resolve();config=verify_sources()
    if subprocess.check_output(['git','-C',str(checkout),'rev-parse','HEAD'],text=True).strip()!=config['commit']:raise ValueError('Upstream commit differs')
    if subprocess.check_output(['git','-C',str(checkout),'status','--porcelain','--untracked-files=no'],text=True).strip():raise ValueError('Upstream must be clean')
    remote=subprocess.check_output(['git','-C',str(checkout),'remote','get-url','origin'],text=True).strip().removesuffix('.git').replace('git@github.com:','https://github.com/')
    if remote!=config['upstream']:raise ValueError('Upstream remote differs')
    for path, digest in config['cuda_tests']['sources'].items():
        if hashlib.sha256((checkout / path).read_bytes()).hexdigest() != digest:
            raise ValueError('Official CUDA source differs: ' + path)
    discovered=discover(checkout,config['library'])
    for path, digest in config.get('example_source_sha256', {}).items():
        if path not in discovered or hashlib.sha256((checkout / path).read_bytes()).hexdigest() != digest:
            raise ValueError('Official example source differs: ' + path)
    if a.update:
        config['examples']=discovered;(ROOT/'upstream/lock.json').write_text(json.dumps(config,indent=2)+'\n')
    elif discovered!=config['examples']:raise ValueError('Example catalog is stale')
    print(f'{len(discovered)} executable official examples verified')


if __name__=='__main__':main()
