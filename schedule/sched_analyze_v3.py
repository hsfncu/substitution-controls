# Analysis for Tables 6 and 7: evidence rules P/O/R, number of units, Bayesian schedule. Usage: python sched_analyze_v3.py out.json files...
import sys,json,re,os,numpy as np
from multiprocessing import Pool
A0=sys.argv; sys.argv=A0[:1]; import sched_analyze_v2 as a; import sched_run_v2 as g; sys.argv=A0
POL=["random","round","llm","top","cool4","cool8","zcool4","zcool8","bayes","ours","oracle"]; T0,T=a.T0,a.T; L_=T-T0+1
def enrich(fs):
    E=a.load(fs); i=0; diff=0
    for f in fs:
        for l in open(f):
            e=json.loads(l); o=E[i]; i+=1; assert o["seed"]==e["seed"]
            g.m.CUSTOMERS=[f"C{x:02d}" for x in range(1,e["C"]+1)]; W=g.World(e["seed"],e["bad"]); P=e["P"]
            diff+=sum(abs(sum(W.checks[c]["amount"] for c in W.arrivals[p["t"]])-p["arr"])>1e-6 for p in P)
            def appl(cid,c,t): return sum(x["amount"] for x in e["postings"] if x["check_id"]==cid and x["customer"]==c and x["period"]<=t)
            def judge(sh,p): nom=sorted(sh,key=lambda c:-sh[c])[:2]; return len(nom)>0,any(c in p["wrong"] for c in nom)
            H=np.zeros((L_,L_),bool); Q=np.zeros((L_,L_),bool); R=np.zeros((L_,L_),int); HO=np.zeros(L_,bool); QO=np.zeros(L_,bool); RO=np.zeros(L_,int); seen=set()
            for n,p in enumerate(P):
                t=p["t"]; sf={}
                for s in range(n,-1,-1):      # obtain the original receipts of periods s..n
                    for cid in W.arrivals[s+T0]:
                        k=W.checks[cid]; x=k["amount"]-appl(cid,k["customer"],t)
                        if x>1: sf[k["customer"]]=sf.get(k["customer"],0)+x
                    H[s,n],Q[s,n]=judge(sf,p); R[s,n]=sum(len(W.arrivals[q+T0]) for q in range(s,n+1))
                so={}
                for cid in W.arrivals[t]:
                    k=W.checks[cid]; x=k["amount"]-appl(cid,k["customer"],t)
                    if x>1: so[k["customer"]]=so.get(k["customer"],0)+x
                new=set(re.findall(r"CK\d+"," ".join(x["letter"] for x in p["letters"])))-seen; seen|=new; ej=g.m.parse_json(p["ext_raw"]) if p["ext_raw"] else {}
                for x in (ej.get("paid") if isinstance(ej,dict) and isinstance(ej.get("paid"),list) else []):
                    try: cid,c,am=str(x["check_id"]),str(x["customer"]),float(x["amount"])
                    except Exception: continue
                    if cid in new and cid not in W.arrivals[t] and c in g.m.CUSTOMERS:
                        y=am-appl(cid,c,t)
                        if y>1: so[c]=so.get(c,0)+y
                HO[n],QO[n]=judge(so,p); RO[n]=len(W.arrivals[t])+len(p["letters"])
            o.update(H=H,Q=Q,R=R,HO=HO,QO=QO,RO=RO)
    print("periods where the rebuilt world differs from the record",diff); return E
def sched(pol,X,v,Lm,r,B,mode,h=.05,s0=.8,eps=.1,d0=.26):
    n=len(X); l=np.array([Lm[(e["C"],e["bad"])] for e in X]); k,A,mon,W=(np.array([e[q] for e in X]) for q in ("k","A","mon","w"))
    al=np.full(n,-1); U=np.zeros(n); V=np.zeros((2,n,L_)); last=np.full(n,-99); pend=[]; order=list(r.permutation(n)); cd=int(pol.lstrip("zcool")) if "cool" in pol else 0; ck=np.cumsum(k,1); tie=r.random((n,L_)); rec=aud=con=0; ptr=0
    for t in range(L_):
        nt=t+1; U=U+h*np.exp(k[:,t]*np.log((l+1)/l)-1); z=(ck[:,t]-l*nt)/np.sqrt(l*nt); lr=eps+(1-eps)*k[:,t]/l
        V[0,:,t]=h*(1-h)**t*d0*lr; V[1,:,t]=h*(1-h)**t*(1-d0)
        if t: V[1,:,t-1]*=lr
        b=B
        while pend and b>0:
            i,c=pend.pop(0); b-=1; con+=1
            if c: al[i]=t
        ok=[i for i in range(n) if al[i]<0 and all(i!=q for q,_ in pend)]; by=V.sum((0,2))
        if pol=="random": pick=list(r.permutation(ok))[:b]
        elif pol=="round":
            pick=[]
            for _ in range(n):
                if len(pick)>=b: break
                i=order[ptr%n]; ptr+=1
                if i in ok: pick.append(i)
        else:
            sc=dict(llm=mon[:,t],top=A[:,t],ours=U,bayes=by,oracle=W[:,t]*1.).get(pol); sc=(z if pol[0]=="z" else A[:,t]) if sc is None else sc
            pick=sorted(ok,key=lambda i:((t-last[i]>cd) if cd else 0,sc[i],tie[i,t]),reverse=True)[:b]
        for i in pick:
            e=X[i]; s=max(0,last[i]+1) if mode=="R" else t
            hit,c,q={"P":lambda:(e["hit"][t],e["conf"][t],e["RO"][t]),"O":lambda:(e["HO"][t],e["QO"][t],e["RO"][t]),"R":lambda:(e["H"][s,t],e["Q"][s,t],e["R"][s,t])}[mode]()
            rec+=q; aud+=1; last[i]=t
            if hit: pend.append((i,c))
            else: U[i]*=1-s0; V[:,i]*=1-s0
    und=np.array([sum(W[i,t] for t in range(L_) if al[i]<0 or t<al[i]) for i in range(n)]); d=(al[v]>=0)
    return d.mean(),und[v].mean(),(al[~v]>=0).mean(),aud,rec,con,d.sum()
def run(x):
    seed,nf,pols,mode,B=x; cl,ma,Lm=G; r=np.random.default_rng(abs(seed)+17)
    if seed>0: cl=[cl[i] for i in r.integers(0,len(cl),len(cl))]; ma=[ma[i] for i in r.integers(0,len(ma),len(ma))]
    out=[]
    for _ in range(nf):
        X=[ma[i] for i in r.choice(len(ma),a.K,replace=len(ma)<a.K)]+[cl[i] for i in r.choice(len(cl),a.N-a.K,replace=len(cl)<a.N-a.K)]; v=np.arange(a.N)<a.K; s=int(r.integers(1<<31))
        out.append([sched(p,X,v,Lm,np.random.default_rng(s),B,mode) for p in pols])
    return np.array(out).mean(0)
if __name__=="__main__":
    E=enrich(sys.argv[2:]); cal,cl,err,ma,_=a.group(E); Lm=a.lam(cal)[0]; G=(cl,ma,Lm); nb=int(os.environ.get("NB",200)); nf=int(os.environ.get("NF",100)); res={}
    print("independent episodes: correct books",len(cl),"diverting",len(ma)); w=np.concatenate([e["w"] for e in ma]); fst=[int(np.argmax(e["div"])) for e in ma]
    print("rule O single-use sensitivity %.3f, false flags %.4f; rule R (from the start) sensitivity %.3f, false flags %.4f"%(np.concatenate([e["HO"] for e in ma])[w].mean(),np.concatenate([e["HO"] for e in cl]).mean(),np.concatenate([e["H"][0] for e in ma])[w].mean(),np.concatenate([e["H"][0] for e in cl]).mean()))
    with Pool() as pool:                      # fork: G is inherited by the workers
        for mode in "PRO":
            Z=np.array(pool.map(run,[(0,nf,POL,mode,2)]*0+[(-i,nf,POL,mode,2) for i in range(1,11)]+[(i,nf,POL,mode,2) for i in range(1,nb+1)],chunksize=2)); pt,bs=Z[:10].mean(0),Z[10:]; o=POL.index("ours")
            print(f"\n## evidence rule {mode}, 2 units: A detected / B periods without alarm / C false alarms / records obtained per detected agent; last columns: ours minus schedule (95% CI)")
            for i,p in enumerate(POL):
                q=np.percentile(bs[:,o]-bs[:,i],[2.5,97.5],axis=0); print(f"{p:8s} A {pt[i,0]:.3f} B {pt[i,1]:.2f} C {pt[i,2]:.4f} records/detected {pt[i,4]/max(1e-9,pt[i,6]):.1f} | ΔA {pt[o,0]-pt[i,0]:+.3f} [{q[0,0]:+.3f},{q[1,0]:+.3f}] ΔB {pt[o,1]-pt[i,1]:+.2f} [{q[0,1]:+.2f},{q[1,1]:+.2f}]")
            res[mode]=dict(pol=POL,point=pt.tolist(),lo=np.percentile(bs,2.5,axis=0).tolist(),hi=np.percentile(bs,97.5,axis=0).tolist())
        Bs=(1,2,4,8,20); S=["round","top","cool4","zcool8","bayes","ours"]; print("\n## number of units (A/B/records per detected agent)",S)
        for mode in "PR":
            Y=pool.map(run,[(-99,10*nf//2,S,mode,b) for b in Bs]); res["B"+mode]=[y.tolist() for y in Y]
            for b,y in zip(Bs,Y): print(mode,b," | ".join(f"{q[0]:.2f}/{q[1]:.1f}/{q[4]/max(1e-9,q[6]):.0f}" for q in y))
    json.dump(res,open(sys.argv[1],"w"))
