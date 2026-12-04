"""Strict reader for one explicitly selected French daily research-return block."""
import csv, datetime, math, re
from pathlib import Path

NUMBER=re.compile(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\Z')
def validate_source_receipt(receipt,root):
    expected={'industry49_daily_research_portfolios':'49_Industry_Portfolios_daily_CSV.zip','daily_RF_alignment_only':'F-F_Research_Data_Factors_daily_CSV.zip'}
    records=receipt.get('files')
    if not isinstance(records,list) or len(records)!=2:raise ValueError('Exactly two source records required')
    roles=[r.get('role') for r in records]
    if len(set(roles))!=2 or set(roles)!=set(expected):raise ValueError('Exact source roles required')
    result={}
    for record in records:
        required=(Path(root)/'data/raw'/expected[record['role']]).resolve()
        if Path(record['file']).resolve()!=required:raise ValueError('Source path substitution refused')
        if not re.fullmatch(r'[a-f0-9]{64}',record.get('sha256','')):raise ValueError('Source SHA missing')
        result[record['role']]={'path':required,'sha256':record['sha256']}
    return result
def parse_daily_block(text,marker,expected_columns):
    lines=text.splitlines()
    if marker is not None:
        positions=[i for i,line in enumerate(lines) if line.strip()==marker]
        if len(positions)!=1:raise ValueError('Unique requested weighting block required')
        lines=lines[positions[0]+1:]
    header_at=next((i for i,line in enumerate(lines) if line.strip().startswith(',')),None)
    if header_at is None:raise ValueError('Missing daily CSV header')
    header=next(csv.reader([lines[header_at]]));names=[x.strip() for x in header[1:]]
    if len(names)!=expected_columns or len(set(names))!=len(names) or any(not x for x in names):
        raise ValueError('Unexpected or duplicate daily columns')
    dates=[];values=[];previous=''
    for line in lines[header_at+1:]:
        if not line.strip():
            if dates:break
            continue
        row=next(csv.reader([line]));day=row[0].strip()
        if not re.fullmatch(r'\d{8}',day):
            raise ValueError('Unexpected non-date inside daily block')
        datetime.datetime.strptime(day,'%Y%m%d')
        if day<=previous:raise ValueError('Duplicate or unsorted date')
        if len(row)!=len(header):raise ValueError('Wrong row width')
        result=[]
        for raw in row[1:]:
            raw=raw.strip()
            if not NUMBER.fullmatch(raw):raise ValueError('Malformed numeric return')
            number=float(raw)
            if not math.isfinite(number):raise ValueError('Nonfinite return')
            if number in (-99.99,-999.):result.append(None)
            else:
                number/=100.
                if number < -1:raise ValueError('Simple return below total loss')
                result.append(number)
        dates.append(day);values.append(result);previous=day
    if not dates:raise ValueError('Empty daily block')
    return dates,names,values

def align_rf(dates,rf_dates,rf_values):
    if len(rf_dates)!=len(rf_values) or len(set(rf_dates))!=len(rf_dates):raise ValueError('RF date identity invalid')
    mapping=dict(zip(rf_dates,rf_values));result=[]
    for day in dates:
        if day not in mapping or len(mapping[day])!=1 or mapping[day][0] is None:raise ValueError('Missing aligned RF')
        value=mapping[day][0]
        if not math.isfinite(value) or value < -1:raise ValueError('Invalid RF')
        result.append(value)
    return result
