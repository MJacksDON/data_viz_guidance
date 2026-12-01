import json, types, os, io, contextlib, sys, unittest
from pathlib import Path
from unittest.mock import patch

p = Path(__file__).resolve().parents[2] / 'ACS_Examples_Builder/RUN_ALL_ACS_EXAMPLES.ipynb'
nb = json.loads(p.read_text())
for c in nb['cells']:
    if c['cell_type'] == 'code':
        compile(''.join(c['source']), str(p), 'exec')
key_code = ''.join(nb['cells'][3]['source'])
run_code = ''.join(nb['cells'][4]['source'])
secret = 'unit-test-key-do-not-publish'
class RequestException(Exception):
    pass
class Response:
    def __init__(self, text='', data=None, status=200):
        self.text, self.data, self.status_code = text, data, status
    def json(self):
        if self.data is None:
            raise ValueError('not JSON')
        return self.data


class TestNotebookApiPreflight(unittest.TestCase):
    def test_key_validation_and_generation_gate(self):
        cases = [
            ('valid JSON', Response(data=[['NAME', 'B19013_001E', 'state'], ['Florida', '1', '12']]), '  '+secret+'\n', True, None),
            ('HTTP 200 invalid key', Response(text='<html><title>Invalid Key</title>'+secret+'</html>'), secret, False, 'Invalid Key'),
            ('blank key', Response(), '  ', False, 'No key entered'),
            ('HTML without key error', Response(text='<html>Service unavailable</html>'), secret, False, 'non-JSON'),
            ('HTTP 503', Response(status=503), secret, False, 'HTTP 503'),
            ('wrong JSON shape', Response(data={'error':'unexpected'}), secret, False, 'expected Florida'),
            ('unavailable estimate', Response(data=[['NAME', 'B19013_001E', 'state'], ['Florida', '-666666666', '12']]), secret, False, 'unavailable'),
            ('network timeout', RequestException('URL could contain '+secret), secret, False, 'could not connect'),
        ]
        for name, response, entered, expect_success, message in cases:
            calls=[]
            def get(*args, **kwargs):
                calls.append((args, kwargs))
                if isinstance(response, Exception):
                    raise response
                return response
            requests = types.ModuleType('requests')
            requests.RequestException, requests.get = RequestException, get
            ns = {'os': os, 'getpass': lambda prompt: entered, '_census_api_preflight_passed': True}
            output = io.StringIO()
            error = None
            with patch.dict(sys.modules, {'requests': requests}), patch.dict(os.environ, {'CENSUS_API_KEY':'stale-key'}, clear=True), contextlib.redirect_stdout(output):
                try:
                    exec(key_code, ns)
                except (ValueError, RuntimeError) as exc:
                    error = str(exc)
                assert ns['_census_api_preflight_passed'] is expect_success, name
                if expect_success:
                    assert os.environ['CENSUS_API_KEY'] == secret
                    assert calls[0][1]['params']['key'] == secret
                else:
                    assert 'CENSUS_API_KEY' not in os.environ
                    assert message in error, (name, error)
                    try:
                        exec(run_code, ns)
                    except RuntimeError as exc:
                        assert 'before starting chart generation' in str(exc)
                    else:
                        raise AssertionError('Chart jobs were not blocked')
                if not entered.strip():
                    assert not calls
                assert secret not in output.getvalue() and secret not in (error or ''), name

    def test_notebook_has_clean_code_cells(self):
        assert all(c['execution_count'] is None and c['outputs']==[] for c in nb['cells'] if c['cell_type']=='code')


if __name__ == '__main__':
    unittest.main()
