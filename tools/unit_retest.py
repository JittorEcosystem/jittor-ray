"""Additional CPU and CUDA evidence, independent of the pinned support state."""
from collections import Counter
import math
import re


def validate(data, config, cuda):
    selection = {'cpu': config['official_nodes'],
                 **{k: config['cuda_tests'][k] for k in ('single', 'dual')}}
    sources = dict(config['cuda_tests']['sources'])
    for node in selection['cpu']:
        path = node.split('::')[0]
        sources[path] = config['files'][path]
    if (data['ray_commit'] != config['commit'] or data['sources'] != sources
            or not re.fullmatch('[0-9a-f]{40}', data['core_commit'])
            or data['fallback_delta'] != 0 or set(data['runs']) != set(selection)):
        raise ValueError('Invalid retest source or execution identity')

    hashes = []
    failures = []
    for group, nodes in selection.items():
        runs = data['runs'][group]
        if set(runs) != {'torch', 'jittor'}:
            raise ValueError('Missing retest backend')
        for role, run in runs.items():
            outcomes = run['outcomes']
            if (set(outcomes) != set(nodes) or len(nodes) != len(outcomes)
                    or set(outcomes.values()) - {'passed', 'failed', 'skipped'}
                    or len(run['raw_sha256']) != (len(nodes) if group == 'dual' else 1)):
                raise ValueError('Incomplete retest selection')
            hashes.extend(run['raw_sha256'])
            skipped = {n for n, v in outcomes.items() if v == 'skipped'}
            if skipped != set(nodes).intersection(cuda['skip_reasons']):
                raise ValueError('Unaccounted retest skips')
            failures.extend((group, role, n) for n, v in outcomes.items() if v == 'failed')
    check = data['transfer_check']
    if (failures != [('single', 'jittor', cuda['transfer_check']['timing_node'])]
            or data['failure']['node'] != failures[0][2] or not data['failure']['assertion']
            or check['core_commit'] != data['core_commit'] or check['ray_commit'] != config['commit']
            or check['backend'] != 'jittor' or check['device'] != 'cuda:0'
            or check['shape'] != cuda['transfer_check']['shape'] or check['dtype'] != 'float32'
            or check['fallback_delta'] != 0
            or check['verified_outputs'] != cuda['transfer_check']['verified_outputs']):
        raise ValueError('Invalid transfer evidence')
    comp = data['comparison']
    if (comp['case'] != 'offline-training' or comp['device'] != 'cpu'
            or comp['level'] != 'L3' or comp['status'] != 'passed'
            or comp['upstream_commit'] != config['commit'] or comp['scalar_observations'] <= 0
            or not math.isfinite(comp['max_abs_error']) or comp['max_abs_error'] < 0
            or set(comp['input_sha256']) != {'candidate', 'oracle'}):
        raise ValueError('Invalid offline comparison')
    hashes.extend([check['raw_sha256'], *comp['input_sha256'].values()])
    if len(set(hashes)) != len(hashes) or any(not re.fullmatch('[0-9a-f]{64}', h) for h in hashes):
        raise ValueError('Invalid retest report digests')


def details(data, en):
    sha = data['core_commit']
    link = f'[`{sha[:8]}`](https://github.com/Jittor/jittor/commit/{sha})'
    lines = ['<a id="unit-retest"></a>', '',
             '### Upstream retest' if en else '### 上游版本复测', '',
             f"Jittor {link} · PyTorch `{data['torch_version']}` · Slurm `{data['job']}`", '',
             f"{data['cpu']} · {data['gpu']} · driver {data['driver']}", '',
             ('Counts show passes, failures and skips in that order. The pinned status is unchanged.'
              if en else '各列依次为通过、失败、跳过的数量。复测不改变锁定版状态。'), '',
             '| Device | Jittor | PyTorch |' if en else '| 设备 | Jittor | PyTorch |',
             '|---|---:|---:|']
    for group, label in [('cpu', 'CPU'), ('single', 'CUDA × 1'), ('dual', 'CUDA × 2')]:
        cells = [label]
        for role in ('jittor', 'torch'):
            counts = Counter(data['runs'][group][role]['outcomes'].values())
            cells.append(' / '.join(str(counts[k]) for k in ('passed', 'failed', 'skipped')))
        lines.append('| ' + ' | '.join(cells) + ' |')
    fail = data['failure']
    lines += ['', f"`{fail['node']}` · `{fail['assertion']}`", '',
              ('The timing assertion failed. A separate correctness check passed for all 30 outputs. '
               'Both backends skipped the same two Arrow cases listed below.' if en else
               '自动搬运耗时断言失败，独立检查的 30 个输出均正确。两端跳过相同的两项 Arrow 测试，节点见下方。'), '']
    return lines
