"""Dense tanh screening: fixed map families, no candidate selection."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import torch
from scipy.optimize import root
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from experiments.weight_initialization import weight_matrix,ridge
from experiments.reduction_screen import direction,paired_screen,SCALES,RMS,T_VALUES,beta_fit

SEED=40326
SEEDS=(0,1,2,3,4)
REGIMES=("breast_gaussian16","mnist_radius28")
FIT=128
SCREEN=32


def data(regime,root_path):
    if regime=="breast_gaussian16":
        ds=load_breast_cancer()
        x,y=ds.data,ds.target
    else:
        from torchvision.datasets import MNIST
        ds=MNIST(str(root_path),train=True,download=True)
        mask=(ds.targets==3)|(ds.targets==8)
        x=ds.data[mask].reshape(-1,784).numpy().astype(np.float64)/255
        y=ds.targets[mask].numpy()
    ids,_=train_test_split(np.arange(len(x)),train_size=FIT,random_state=41591,stratify=y)
    x=StandardScaler().fit_transform(x[ids])
    if regime=="mnist_radius28":
        x=PCA(n_components=64,random_state=41591).fit_transform(x)
    return x,ids


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=Path("outputs/dense_reduction_screen"))
    p.add_argument("--data",type=Path,default=Path("data"))
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    if any(a.out.iterdir()):
        raise FileExistsError("Use empty output directory")
    torch.set_num_threads(1)
    meta=dict(regimes=REGIMES,seeds=SEEDS,fit_size=FIT,screen_size=SCREEN,
        scales=SCALES,rms=RMS,t_values=T_VALUES,families=["gaussian","sphere"],
        directions=2,seed=SEED,coverage_gate=.8,reference_rule="hybr zero then two uniform starts",
        input_scale=.25,reference_tol=1e-8,completed=False,
        note="MNIST is a new representative radius-2.8 map, not claimed exact historical replication")
    (a.out/"config.json").write_text(json.dumps(meta,indent=2)+"\n")
    fits=[]
    with (a.out/"screen.csv").open("w",newline="",encoding="utf-8") as handle:
        writer=None
        for regime in REGIMES:
            x,ids=data(regime,a.data)
            meta[regime+"_fit_ids"]=ids.tolist()
            d=24 if regime=="breast_gaussian16" else 128
            for seed in SEEDS:
                rng=np.random.default_rng(seed)
                g=rng.standard_normal((d,d))
                w=weight_matrix(g,"gaussian",1.6)
                if d==128:
                    w*=2.8/max(abs(np.linalg.eigvals(w)))
                u=rng.standard_normal((d,x.shape[1]))*.25/np.sqrt(x.shape[1])
                b=x@u.T+rng.normal(0,.05,d)
                refs=[]
                valid=[]
                fc=jc=0
                for i,bi in enumerate(b):
                    def residual(z):
                        nonlocal fc
                        fc+=1
                        return z-np.tanh(w@z+bi)
                    def jac(z):
                        nonlocal jc
                        jc+=1
                        return np.eye(d)-(1-np.tanh(w@z+bi)**2)[:,None]*w
                    for z0 in (np.zeros(d),rng.uniform(-1,1,d),rng.uniform(-1,1,d)):
                        sol=root(residual,z0,jac=jac,method="hybr",tol=1e-10)
                        if np.isfinite(sol.x).all() and np.linalg.norm(residual(sol.x))<=1e-8:
                            refs.append(sol.x)
                            valid.append(i)
                            break
                row=dict(regime=regime,seed=seed,fit_valid=len(valid),fit_size=FIT,
                    spectral_radius=float(max(abs(np.linalg.eigvals(w)))),reference_F=fc,reference_J=jc,
                    executed=int(len(valid)>=.8*FIT),feature_F=0,screen_F=0,beta=None)
                if row["executed"]:
                    ref=np.stack(refs)
                    bv=b[valid]
                    x1=np.tanh(bv)
                    c1=ridge(x1,ref,True)
                    z=np.column_stack((x1,np.ones(len(x1))))@c1
                    r=np.tanh(z@w.T+bv)-z
                    c=ridge(r,ref-z,False)
                    row["feature_F"]=2*len(valid)
                    row["beta"]=beta_fit(torch.from_numpy(r),torch.from_numpy(ref-z))
                    # First 32 calibration positions, never replace failures with later inputs.
                    eligible=np.array(valid)<SCREEN
                    z,r,ref,bv=[torch.from_numpy(v[eligible]) for v in (z,r,ref,bv)]
                    delta=ref-z
                    wt,ct=torch.from_numpy(w),torch.from_numpy(c)
                    sid=np.asarray(valid)[eligible]
                    gen=torch.Generator().manual_seed(SEED+seed)
                    for family in meta["families"]:
                        for k in range(2):
                            u=direction(delta,gen,family)
                            records=paired_screen(lambda p:torch.tanh(p@wt.T+bv)-p,z,r,delta,u,lambda v:v@ct)
                            row["screen_F"]+=32*len(z)
                            for rec in records:
                                for j,idx in enumerate(sid):
                                    entry=dict(regime=regime,seed=seed,sample=int(ids[idx]),family=family,direction=k,t=rec["t"],
                                        eligible=int(u[j].norm()>1e-12),direction_norm=float(u[j].norm()))
                                    entry.update({key:float(v[j]) for key,v in rec.items() if key!="t"})
                                    if writer is None:
                                        writer=csv.DictWriter(handle,fieldnames=list(entry))
                                        writer.writeheader()
                                    writer.writerow(entry)
                fits.append(row)
                handle.flush()
                (a.out/"fit.json").write_text(json.dumps(fits,indent=2)+"\n")
                print(regime,seed,row["fit_valid"],flush=True)
    meta["completed"]=True
    (a.out/"config.json").write_text(json.dumps(meta,indent=2)+"\n")


if __name__=="__main__":
    main()
