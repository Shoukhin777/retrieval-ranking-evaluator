# Created and owned by Shoukhin.
"""Offline ranking evaluation with explicit cutoff semantics."""
import argparse,json,math
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>200:raise ValueError("invalid identifier")
    return x
def dcg(values):return sum((2**v-1)/math.log2(i+2) for i,v in enumerate(values))
def evaluate(d):
    if not isinstance(d,dict):raise ValueError("object required")
    k=d.get("k")
    if type(k) is not int or not 1<=k<=10000:raise ValueError("invalid cutoff")
    queries=d.get("queries")
    if not isinstance(queries,list) or not 1<=len(queries)<=10000:raise ValueError("invalid queries")
    seen=set();rows=[];size=0
    for q in queries:
        if not isinstance(q,dict):raise ValueError("invalid query")
        i=ident(q.get("id"));ranked=q.get("ranked");judgments=q.get("judgments")
        if i in seen or not isinstance(ranked,list) or not isinstance(judgments,dict):raise ValueError("invalid query data")
        seen.add(i);size+=len(ranked)+len(judgments)
        if size>200000:raise ValueError("evaluation too large")
        ranked=[ident(x) for x in ranked]
        if len(set(ranked))!=len(ranked):raise ValueError("duplicate ranked result")
        for name,grade in judgments.items():
            ident(name)
            if type(grade) is not int or not 0<=grade<=5:raise ValueError("invalid grade")
        results=ranked[:k];grades=[judgments.get(x,0) for x in results]
        relevant=sum(x>0 for x in judgments.values());hits=sum(x>0 for x in grades)
        first=next((n+1 for n,x in enumerate(grades) if x>0),None)
        ideal=dcg(sorted(judgments.values(),reverse=True)[:k])
        rows.append({"id":i,"returned":len(results),"relevant_retrieved":hits,"judged_relevant":relevant,
                     "unjudged":sum(x not in judgments for x in results),"precision":hits/k,
                     "recall":hits/relevant if relevant else None,"reciprocal_rank":1/first if first else 0.0,
                     "ndcg":min(1.0,dcg(grades)/ideal) if ideal else None})
    def mean(name):
        values=[r[name] for r in rows if r[name] is not None]
        return sum(values)/len(values) if values else None
    rows.sort(key=lambda r:r["id"])
    return {"k":k,"queries":rows,"macro":{n:mean(n) for n in ("precision","recall","reciprocal_rank","ndcg")}}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=evaluate(json.load(f))
        print(json.dumps(r,indent=2,allow_nan=False))
    except (OSError,ValueError):p.error("invalid retrieval evaluation")
if __name__=="__main__":main()
