"""Verify that metadata reflects actual input mode, including mocked API runs."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import pandas as pd

ROOT=Path(__file__).resolve().parents[2]

class ExecutionMetadataTests(unittest.TestCase):
    def exercise(self, name):
        path=ROOT/'ACS_Examples_Builder/examples/python/01_bubble_scatter'/f'{name}.py'
        spec=importlib.util.spec_from_file_location('metadata_'+name,path)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        csv=ROOT/'assets/examples'/name/f'{name}_data.csv'
        frame=pd.read_csv(csv)
        for mode in ['csv','api']:
            with self.subTest(chart=name,mode=mode), tempfile.TemporaryDirectory() as folder:
                with patch.object(module,'fetch_data',return_value=frame) as fetch, patch.object(module,'draw_chart'):
                    module.run(source=mode,input_file=str(csv) if mode=='csv' else None,
                               output_dir=folder,api_key='mock-not-a-credential')
                    self.assertEqual(fetch.call_count, int(mode=='api'))
                manifest=json.loads((Path(folder)/f'{name}_manifest.json').read_text())
                self.assertEqual(manifest['api_used'],mode=='api')
                self.assertEqual(manifest['live_census_api_execution'],'completed' if mode=='api' else 'not used')
                self.assertNotIn('mock-not-a-credential',json.dumps(manifest))
    def test_bubble_api_and_local_metadata(self):
        self.exercise('bubble_chart')
    def test_scatter_api_and_local_metadata(self):
        self.exercise('scatter_plot')

if __name__=='__main__':unittest.main()
