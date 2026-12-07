import csv, platform, statistics, time, tracemalloc, json
from rating import generate, baseline, build_index, indexed

def measure(fn):
    times=[]
    for _ in range(5):
        start=time.perf_counter(); fn(); times.append((time.perf_counter()-start)*1000)
    return statistics.median(times)

def peak(fn):
    tracemalloc.start()
    try:
        fn(); return tracemalloc.get_traced_memory()[1]/1024
    finally: tracemalloc.stop()

def main():
    env={'python':platform.python_version(),'platform':platform.platform(),'requests':500,'repetitions':5}
    print(json.dumps(env)); rows=[]
    for n in (1000,10000,50000,100000):
        f,r=generate(n); idx=build_index(f)
        a=lambda:baseline(f,r); b=lambda:indexed(idx,r); c=lambda:indexed(build_index(f),r)
        assert a()==b()==c()
        am,bm,cm=map(measure,(a,b,c))
        row=dict(factors=n,requests=len(r),baseline_ms=round(am,4),indexed_ms=round(bm,4),build_ms=round(measure(lambda:build_index(f)),4),end_to_end_ms=round(cm,4),speedup=round(am/cm,2),baseline_peak_kib=round(peak(a),2),optimized_peak_kib=round(peak(c),2),match=True)
        rows.append(row); print(json.dumps(row),flush=True)
    with open('benchmark_results.csv','w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    with open('environment.json','w') as out: json.dump(env,out,indent=2)
    print('PASS: all premium outputs match; results saved.')
if __name__=='__main__': main()
