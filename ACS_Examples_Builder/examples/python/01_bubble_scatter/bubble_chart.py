"""Accessible ACS state-level bubble chart; portable public multi-source example.

Install: python -m pip install requests pandas matplotlib
Run: python bubble_chart.py --states Florida,Georgia,Texas,Virginia --out ./bubble_outputs
Optional: set CENSUS_API_KEY in your environment. Do not store keys in source.
"""
import argparse
import json
import os
import platform
from pathlib import Path
from matplotlib.ticker import StrMethodFormatter

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['svg.fonttype']='none'
import numpy as np
import pandas as pd
import requests

YEAR = 2024  # ACS 1-year Detailed Tables; validate variable mappings before adapting to another year.
BASE = f'https://api.census.gov/data/{YEAR}/acs/acs1'
FIELDS = ['NAME','B19013_001E','B19013_001M','B17001_001E','B17001_002E','B17001_002M','B01003_001E']
DEFAULT_STATES = 'Florida,Georgia,Maryland,Texas,Virginia'


def fetch_data(session=None, key=None):
    client = session if session is not None else requests
    params = {'get': ','.join(FIELDS), 'for': 'state:*'}
    if key:
        params['key'] = key
    try:
        response = client.get(BASE, params=params, timeout=45)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f'Census API network/HTTP error: {exc}') from exc
    try:
        payload = response.json()
    except ValueError as exc:
        raise RuntimeError(f'Census API returned non-JSON content (HTTP {response.status_code}, '
                           f'content-type {response.headers.get("Content-Type", "unknown")}); '
                           'verify API access, key activation, and endpoint.') from exc
    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[0], list):
        raise ValueError('Unexpected Census API response structure')
    header, *rows = payload
    if len(header) != len(set(header)) or not set(FIELDS+['state']).issubset(header):
        raise ValueError('Missing or repeated required Census API fields')
    if any(len(r)!=len(header) for r in rows):
        raise ValueError('Inconsistent row width in Census API response')
    return pd.DataFrame(rows, columns=header)


def prepare(data, states):
    if not states or len(set(states)) != len(states):
        raise ValueError('Choose one or more unique state names')
    selected = data.loc[data['NAME'].isin(states)].copy()
    if len(selected) != len(states) or selected['NAME'].duplicated().any():
        missing = sorted(set(states)-set(selected['NAME']))
        raise ValueError(f'Unknown or missing states: {missing}; use full Census state names')
    values = FIELDS[1:]
    for field in values:
        selected[field] = pd.to_numeric(selected[field], errors='coerce')
        if selected[field].isna().any() or (selected[field] < 0).any():
            raise ValueError(f'Missing, suppressed, or invalid {field} for selected states')
    if (selected['B17001_001E'] <= 0).any() or (selected['B01003_001E'] <= 0).any():
        raise ValueError('Population denominator and total population must be positive')
    if (selected['B17001_002E'] > selected['B17001_001E']).any():
        raise ValueError('Poverty numerator cannot exceed poverty-universe denominator')
    # Exclude invalid Census sentinel estimates (negative values), enforce sensible MOEs.
    result = pd.DataFrame({
        'state': selected['NAME'].to_numpy(),
        'median_household_income_usd': selected['B19013_001E'].to_numpy(float),
        'income_moe_90_usd': selected['B19013_001M'].to_numpy(float),
        'poverty_universe': selected['B17001_001E'].to_numpy(float),
        'below_poverty_count': selected['B17001_002E'].to_numpy(float),
        'below_poverty_count_moe_90': selected['B17001_002M'].to_numpy(float),
        'total_population': selected['B01003_001E'].to_numpy(float),
    })
    result['poverty_percent'] = 100.0 * result['below_poverty_count'] / result['poverty_universe']
    result['year'] = YEAR
    result['source_dataset'] = '2024 ACS 1-year Detailed Tables'
    if not result['poverty_percent'].between(0, 100).all():
        raise ValueError('Poverty percentage outside 0-100')
    # No MOE for the derived ratio is asserted by this demonstration.
    # Published numerator and income MOEs are retained for downstream evaluation.
    return result.sort_values('state').reset_index(drop=True)


def draw_chart(frame, out):
    b = frame.sort_values('total_population', ascending=False)
    fig, ax = plt.subplots(figsize=(11, 7.5))
    fig.subplots_adjust(left=.11, right=.97, top=.88, bottom=.20)
    area = b.total_population / b.total_population.max() * 1050
    ax.scatter(b.median_household_income_usd, b.poverty_percent, s=area,
               color='#B7D3DF', edgecolor='#174C67', linewidth=1.3)
    offsets = {'Florida':(-12, -23), 'Georgia':(20, -10), 'Texas':(8, 18), 'Virginia':(-16, 15)}
    for _, r in b.iterrows():
        ax.annotate(r.state, (r.median_household_income_usd, r.poverty_percent),
                    xytext=offsets.get(r.state, (8, 12)), textcoords='offset points',
                    ha='right' if r.state in ['Florida', 'Virginia'] else 'left',
                    color='#162C3C', fontsize=11)
    for value in [5_000_000, 15_000_000, 30_000_000]:
        ax.scatter([], [], s=value/b.total_population.max()*1050,
                   color='#B7D3DF', edgecolor='#174C67', label=f'{value/1e6:g} million people')
    ax.legend(title='Bubble area: total population', loc='upper right',
              handleheight=2.7, labelspacing=1.4, borderpad=1)
    ax.set(xlim=(max(0, b.median_household_income_usd.min()*.84), b.median_household_income_usd.max()*1.06),
           ylim=(0, max(18, b.poverty_percent.max()*1.35)), xlabel='Median household income (2024 dollars)',
           ylabel='Below poverty threshold (% of poverty-status universe)',
           title='Income, poverty percentage and population — 2024 ACS 1-Year')
    ax.xaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
    ax.grid(axis='y', color='#D5D5D5', linewidth=.6)
    ax.set_axisbelow(True)
    fig.text(.11, .065, 'Source: U.S. Census Bureau, 2024 ACS 1-Year, B19013, B17001 and B01003.\n'
             'Poverty percentage is derived. Published income/count MOEs are in the table; no ratio MOE is calculated.\n'
             f'Bubble area is proportional to population. {len(b)} state estimates do not establish causation.', fontsize=9)
    for extension in ['png', 'svg']:
        fig.savefig(out/f'bubble_chart.{extension}', dpi=180, facecolor='white')
    plt.close(fig)


def save_outputs(df, out, states):
    out.mkdir(parents=True,exist_ok=True)
    csv_path = out/'bubble_chart_data.csv'
    df.to_csv(csv_path,index=False)
    accessible = df[['state','median_household_income_usd','income_moe_90_usd',
                     'poverty_percent','below_poverty_count','below_poverty_count_moe_90',
                     'poverty_universe','total_population']].copy()
    html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            '<title>2024 ACS bubble chart data</title></head><body>'
            '<h1>2024 ACS: state income, poverty, and population</h1>'
            '<p>The poverty percentage is a derived point estimate. The displayed MOEs refer to '
            'published income and below-poverty counts, not to the derived percentage. '
            'Bubble area is proportional to total population.</p>' +
            accessible.to_html(index=False, border=1,classes='data-table',escape=True) + '</body></html>')
    (out/'bubble_chart_table.html').write_text(html,encoding='utf-8')
    # An individualized alternative-text DRAFT; manual editorial assessment needed.
    txt = ('Bubble chart of 2024 ACS 1-year estimates for '+', '.join(states)+'. '
           'Horizontal axis: median household income in dollars. Vertical axis: estimated '
           'percentage of people below poverty threshold among the poverty-status universe. '
           'Bubble area represents total population, not household counts. State names identify '
           'the points. Full values and published margins of error are in the accompanying table. '
           'The chart does not establish causation or statistical significance.\n')
    (out/'bubble_chart_alt_text_draft.txt').write_text(txt,encoding='utf-8')
    draw_chart(df,out)
    checks = {
        'required_state_rows':bool(len(df)==len(states)),
        'one_row_per_state':bool(not df['state'].duplicated().any()),
        'nonnegative_population':bool((df['total_population']>0).all()),
        'valid_poverty_fraction':bool(df['poverty_percent'].between(0,100).all()),
        'population_proportional_bubble_area':True,
        'moe_for_derived_ratio_claimed':False,
    }
    assert all(v for k,v in checks.items() if k!='moe_for_derived_ratio_claimed')
    manifest={'source':BASE,'year':YEAR,'variables':FIELDS,'states':states,
              'point_estimate_definition':'100 * B17001_002E / B17001_001E',
              'size_encoding':'bubble marker area in points squared proportional to B01003_001E',
              'moe_note':'No derived poverty percentage MOE computed; published count and income MOEs retained.',
              'python':platform.python_version(),'pandas':pd.__version__,
              'matplotlib':matplotlib.__version__,'checks':checks,
              'manual_accessibility_verification':'NOT PERFORMED',
              'live_census_api_execution':'not recorded by save_outputs; run sets actual input mode'}
    (out/'bubble_chart_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    return checks


# GB-DATA-001: source-independent adapter. Preserve original Census field identifiers.
NORMALIZED_TO_CENSUS = {
    'state': 'NAME',
    'median_household_income_usd': 'B19013_001E',
    'income_moe_90_usd': 'B19013_001M',
    'poverty_universe': 'B17001_001E',
    'below_poverty_count': 'B17001_002E',
    'below_poverty_count_moe_90': 'B17001_002M',
    'total_population': 'B01003_001E',
}


def standardize_input(frame):
    """Accept Census raw or a documented normalized analytical schema."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError('Provide a Pandas DataFrame')
    result = frame.copy()
    if set(NORMALIZED_TO_CENSUS).issubset(result.columns):
        # The normalized columns are not a new data source; preserve their measure definitions.
        result = result.rename(columns=NORMALIZED_TO_CENSUS)
    if 'year' in result.columns and not pd.to_numeric(result['year'], errors='coerce').eq(YEAR).all():
        raise ValueError('This example expects reference year 2024; revise the code and source labels for another year')
    required = set(FIELDS)
    missing = sorted(required.difference(result.columns))
    if missing:
        raise ValueError('Missing required input fields: ' + ', '.join(missing))
    if result['NAME'].isna().any() or result['NAME'].astype(str).str.strip().eq('').any():
        raise ValueError('Missing geography names')
    return result


def read_input_file(path, sheet=0):
    p = Path(path).expanduser()
    if not p.is_file():
        raise FileNotFoundError(f'Input file does not exist: {p}')
    if p.suffix.lower() == '.csv':
        data = pd.read_csv(p, dtype={'state': 'string'}, low_memory=False)
    elif p.suffix.lower() == '.xlsx':
        data = pd.read_excel(p, sheet_name=sheet, engine='openpyxl')
    else:
        raise ValueError('Only .csv and .xlsx input files are supported')
    return standardize_input(data)


def run(*, source='csv', input_file=None, dataframe=None, states=None,
        output_dir='./bubble_outputs', sheet=0, session=None, api_key=None):
    """Run the same validation and chart generation for all input modes.

    `source='dataframe'` does not require a file; API credentials are used only in `api` mode.
    """
    if source not in {'api', 'csv', 'excel', 'dataframe'}:
        raise ValueError('source must be api, csv, excel or dataframe')
    if source == 'api':
        if not (api_key or os.getenv('CENSUS_API_KEY', '').strip()):
            raise RuntimeError('API mode requires CENSUS_API_KEY or the api_key argument')
        data = standardize_input(fetch_data(session=session, key=api_key or os.environ['CENSUS_API_KEY']))
    elif source == 'dataframe':
        data = standardize_input(dataframe)
    else:
        if not input_file:
            raise ValueError(f'{source} mode requires input_file')
        if source == 'csv' and Path(input_file).suffix.lower() != '.csv':
            raise ValueError('CSV mode requires a .csv file')
        if source == 'excel' and Path(input_file).suffix.lower() != '.xlsx':
            raise ValueError('Excel mode requires a .xlsx file')
        data = read_input_file(input_file, sheet=sheet)
    if states is None:
        states = sorted(data['NAME'].astype(str).unique().tolist())
    elif isinstance(states, str):
        states = [v.strip() for v in states.split(',') if v.strip()]
    if not states:
        raise ValueError('No states available after filtering')
    validated = prepare(data, states)
    out = Path(output_dir).expanduser().resolve()
    checks = save_outputs(validated, out, states)
    manifest_path = next(out.glob('*manifest.json'))
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    manifest.update({'source': BASE if source == 'api' else 'analyst-provided dataset (metadata must be verified)',
                     'input_mode': source,
                     'source_file': str(Path(input_file).name) if input_file else None,
                     'api_used': source == 'api',
                     'live_census_api_execution': 'completed' if source == 'api' else 'not used',
                     'user_provided_data': source != 'api',
                     'input_schema': 'Census raw or normalized',
                     'manual_accessibility_verification': 'NOT PERFORMED'})
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(f'Created outputs in {out} from {source}; checks: {checks}')
    return validated


def main(argv=None, session=None):
    parser = argparse.ArgumentParser(description='Multi-source bubble chart (GB-DATA-001)')
    parser.add_argument('--source', choices=['api', 'csv', 'excel'], default='csv',
                        help='CSV default; API must be explicitly chosen')
    parser.add_argument('--input', default=None, help='CSV/XLSX input file; not used in API mode')
    parser.add_argument('--sheet', default='0', help='Excel sheet index or name')
    parser.add_argument('--states', default=None, help='Optional comma-separated full state names')
    parser.add_argument('--out', default='./bubble_outputs', help='User-chosen output directory')
    args = parser.parse_args(argv)
    sheet = int(args.sheet) if args.sheet.isdigit() else args.sheet
    return run(source=args.source, input_file=args.input, sheet=sheet,
               states=args.states, output_dir=args.out, session=session)


if __name__ == '__main__':
    main()
