"""Read-once extension helpers. No filesystem I/O or data acquisition at import."""
import csv
from datetime import datetime
import hashlib
import io
import math
import zipfile

def checked_member(data,expected_sha,member):
    if hashlib.sha256(data).hexdigest()!=expected_sha:
        raise ValueError('Cached source SHA mismatch')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        entries=archive.infolist()
        if len(entries)!=1 or entries[0].filename!=member or entries[0].file_size>40_000_000:
            raise ValueError('Unexpected cached ZIP member')
        return archive.read(member).decode('ascii')

def parse_extension(text,marker,columns,start='20260101',end='20260930'):
    lines=text.splitlines()
    if marker is not None:
        matches=[i for i,line in enumerate(lines) if line.strip()==marker]
        if len(matches)!=1:raise ValueError('Expected unique declared weighting block')
        pos=matches[0]+1
        while pos<len(lines) and not lines[pos].strip():pos+=1
    else:
        matches=[i for i,line in enumerate(lines) if [v.strip() for v in next(csv.reader([line]))]==['','Mkt-RF','SMB','HML','RF']]
        if len(matches)!=1:raise ValueError('Expected unique RF header')
        pos=matches[0]
    header=[s.strip() for s in next(csv.reader([lines[pos]]))]
    if len(header)!=columns+1 or header[0]!='' or len(set(header[1:]))!=columns or any(not x for x in header[1:]):
        raise ValueError('Unexpected source header')
    dates=[];values=[];previous=None
    for line in lines[pos+1:]:
        row=[s.strip() for s in next(csv.reader([line]))]
        if not row or not any(row):break
        if len(row)==1 and row[0].startswith('Average '):break
        if len(row[0])!=8 or not row[0].isdigit():
            raise ValueError('Malformed daily observation inside declared block')
        day=row[0]
        try:datetime.strptime(day,'%Y%m%d')
        except ValueError:raise ValueError('Invalid calendar date') from None
        if previous is not None and day<=previous:raise ValueError('Duplicate or unordered source date')
        previous=day
        if day>end:raise ValueError('Source period exceeds frozen extension end')
        # Historical values are not reparsed: consume original normalized prefix.
        if day<start:continue
        if len(row)!=columns+1:raise ValueError('Wrong source field count')
        parsed=[]
        for token in row[1:]:
            try:value=float(token)
            except ValueError:raise ValueError('Nonnumeric source value') from None
            if not math.isfinite(value) or value in (-99.99,-999.) or value < -100:
                raise ValueError('Missing or invalid source simple return')
            parsed.append(value/100.)
        dates.append(day);values.append(parsed)
    if not dates:raise ValueError('No extension observations')
    return dates,header[1:],values
