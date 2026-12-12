"""Batch usage reconciliation"""
import sys, csv, re, json, datetime, collections
from pathlib import Path
from fractions import Fraction
from decimal import Decimal

def require(test, message):
    if not test:
        raise ValueError(message)

def number(s, minimum=1, maximum=1000000):
    require(s.isascii() and s.isdigit() and minimum<=int(s)<=maximum, 'Integer out of range: '+s)
    return int(s)

def clean(s):
    require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}',s), 'Use plain identifiers only')
    return s

def run(rows):

    from decimal import getcontext
    getcontext().prec=60
    seen=set()
    planned=actual=Decimal(0)
    yield ['job','unit','planned_amount','recorded_amount','difference']
    for job,unit,plan,used,rate in rows:
        require(clean(job) not in seen and unit in ('clip','second','image'),'Duplicate job or invalid unit')
        seen.add(job)
        require(all(re.fullmatch('[0-9]{1,10}([.][0-9]{1,10})?',s) for s in (plan,used,rate)),'Invalid amount')
        p,u,r=map(Decimal,(plan,used,rate))
        require(unit=='second' or (p%1==0 and u%1==0),'Clips and images require integer quantities')
        planned+=p*r
        actual+=u*r
        yield job,unit,format(p*r,'f'),format(u*r,'f'),format((u-p)*r,'f')
    yield 'TOTAL','',format(planned,'f'),format(actual,'f'),format(actual-planned,'f')

FIELDS='job,unit,planned,used,rate'

if __name__ == '__main__':
    source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('example.csv')
    try:
        with source.open(encoding='utf-8-sig',newline='') as stream:
            reader=csv.reader(stream)
            require(next(reader,[])==FIELDS.split(','),'Expected columns: '+FIELDS)
            rows=list(reader)
        require(0<len(rows)<=10000,'Expected 1 to 10000 rows')
        require(all(len(r)==len(FIELDS.split(',')) for r in rows),'Incorrect column count')
        results=list(run(rows))
        sys.stdout.reconfigure(encoding='utf-8')
        writer=csv.writer(sys.stdout,lineterminator='\n')
        writer.writerows(results)
    except (OSError,ValueError,csv.Error,ArithmeticError) as err:
        sys.exit('Input error: '+str(err))
