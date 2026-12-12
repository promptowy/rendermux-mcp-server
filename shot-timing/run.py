"""Frame-accurate edit handoff"""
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

    def clock(n):
        seconds,frame=divmod(n,fps)
        hours,rest=divmod(seconds,3600)
        minutes,seconds=divmod(rest,60)
        return f'{hours:02}:{minutes:02}:{seconds:02}:{frame:02}'
    fps=number(rows[0][1],1,120)
    head=0
    yield ['shot','timeline_in','timeline_out_exclusive','frames','left_handle','right_handle','handles']
    for name,rate,total,start,end,pad in rows:
        n,i,o,p=number(total),number(start,0),number(end),number(pad,0)
        require(number(rate)==fps and i<o<=n,'Mixed fps or invalid frame bounds')
        yield clean(name),clock(head),clock(head+o-i),o-i,i,n-o,'ok' if min(i,n-o)>=p else 'short'
        head+=o-i

FIELDS='shot,fps,source_frames,in_frame,out_frame,required_handles'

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
