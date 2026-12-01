"""Redraw four layouts from saved ACS values, using the actual chart generators.

Run from the repository root: python review/rebuild_reviewed_acs_layouts.py
No API query or credential is used. Does not overwrite the archived analyst run.
Data CSVs and their original retrieval provenance are preserved.
"""
import argparse
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'ACS_Examples_Builder/examples/python'


def rebuild(assets=None):
    assets = Path(assets or ROOT/'assets/examples').resolve()
    csvs = [assets/'bubble_chart/bubble_chart_data.csv',
            assets/'nested_categories/nested_categories_acs.csv',
            assets/'stacked_area/stacked_area_acs_data.csv']
    before = {str(p.relative_to(assets)): hashlib.sha256(p.read_bytes()).hexdigest() for p in csvs}
    jobs = [
        ('01_bubble_scatter', 'import bubble_chart as m; m.draw_chart(d, out)', csvs[0]),
        ('03_components', 'import nested_categories as m; m.draw_origin_chart(d, out)', csvs[1]),
        ('02_time_series', 'import stacked_area as m; [m.draw_and_save(d, s, out) for s in sorted(d.state.unique())]', csvs[2]),
    ]
    for folder, action, csv in jobs:
        code = ('import sys; from pathlib import Path; import pandas as pd; '
                'p=Path(sys.argv[1]); d=pd.read_csv(p); out=p.parent; ' + action)
        subprocess.run([sys.executable, '-c', code, str(csv)], cwd=SCRIPTS/folder, check=True)
    after = {str(p.relative_to(assets)): hashlib.sha256(p.read_bytes()).hexdigest() for p in csvs}
    if before != after:
        raise RuntimeError('Layout replay changed a source CSV')
    report = {
        'review_utc': datetime.now(timezone.utc).isoformat(),
        'data_source': 'Saved analyst Colab run validation_20261201_034300_389013_UTC; no new API query',
        'figures_rebuilt': ['bubble_chart/bubble_chart', 'nested_categories/nested_b03002',
                            'stacked_area/stacked_area_florida', 'stacked_area/stacked_area_georgia'],
        'changes': ['Separate bubble size-key symbols', 'Move origin legend above bars',
                    'Reserve stacked-area footer space and move legend above plot',
                    'Use common zero-based scale for selected stacked-area states'],
        'data_values_changed': False, 'csv_sha256': after,
        'generator_sha256': {str((SCRIPTS/f/name).relative_to(ROOT)): hashlib.sha256((SCRIPTS/f/name).read_bytes()).hexdigest()
                            for f,name in [('01_bubble_scatter','bubble_chart.py'),('03_components','nested_categories.py'),('02_time_series','stacked_area.py')]},
        'render_environment': {'python': platform.python_version(), 'pandas': __import__('pandas').__version__,
                               'matplotlib': __import__('matplotlib').__version__},
        'manual_published_page_accessibility': 'not performed',
    }
    for key,stem in [('bubble_chart','bubble_chart_manifest.json'),('scatter_plot','scatter_plot_manifest.json')]:
        path=assets/key/stem
        manifest=json.loads(path.read_text())
        if manifest.get('api_used') is True:
            manifest['live_census_api_execution']='completed'
            manifest['execution_evidence']='validation_20261201_034300_389013_UTC (supplied executed notebook and run manifest)'
        if key=='bubble_chart':
            manifest['layout_replay']={'uses_saved_values':True,'api_called':False,'record':'review/ACS_LAYOUT_REVIEW.json'}
        path.write_text(json.dumps(manifest,indent=2)+'\n')
    (ROOT/'review/ACS_LAYOUT_REVIEW.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Redrew four figures from saved values; all three source CSV hashes unchanged.')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets-root',type=Path)
    rebuild(parser.parse_args().assets_root)
