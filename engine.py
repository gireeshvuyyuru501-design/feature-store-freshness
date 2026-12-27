import math, random, statistics, hashlib, json, sqlite3, tempfile, pathlib, collections, time, heapq, re, itertools, hmac
from statistics import mean, median

def result(metrics, chart, points, columns, rows, note):
    return dict(metrics=metrics, chart=chart, points=points, columns=columns, rows=rows, note=note)
def pct(x): return f'{100*x:.1f}%'
def f(x): return f'{x:.3f}'
def mae(a,b): return mean(abs(x-y) for x,y in zip(a,b))
def accuracy(a,b): return mean(x==y for x,y in zip(a,b))
def sigmoid(x): return 1/(1+math.exp(-max(-30,min(30,x))))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def percentile(a,q): return sorted(a)[min(len(a)-1,max(0,math.ceil(q*len(a))-1))]

def run(s):
    history={k:[(t,k*10+t*.4) for t in range(0,100,7+k)] for k in range(5)};rows=[];points=[];stale=0;leaks=0
    for i in range(30):
        k=i%5;t=9+i*3;prior=[(a,b) for a,b in history[k] if a<=t];timestamp,value=max(prior) if prior else (-1,0);latest=history[k][-1][0];age=t-timestamp;leaks+=latest>t;flag=age>5+s;stale+=flag;rows.append((k,t,timestamp,round(value,2),age,'Stale' if flag else 'Fresh',latest));points.append((str(i+1),max(0,latest-t),age))
    assert all(row[2]<=row[1] for row in rows)
    return result([('Training examples','30','Point-in-time feature join'),('Future leakage prevented',str(leaks),'Latest-only baseline'),('Stale records',str(stale),f'Age > {5+s} units'),('Join coverage','100%','Historical records available')],('Temporal join exposure (time units)','Future leakage','Feature age'),points,['Entity','Event t','Feature t','Value','Age','Freshness','Latest t'],rows,'In-memory as-of join with freshness rule; no Feast registry, DuckDB or production event clock.')
