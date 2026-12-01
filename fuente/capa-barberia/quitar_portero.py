import sys,re,os
root=sys.argv[1]; res=[]
for dp,dn,fn in os.walk(root):
    if '.git' in dp.split(os.sep): continue
    for f in fn:
        if not f.endswith('.html'): continue
        p=os.path.join(dp,f); t=open(p,encoding='utf-8',errors='surrogateescape').read()
        if "reg('seguridad'" not in t: continue
        L=t.split('\n')
        a=[i for i,l in enumerate(L) if l.startswith('/* ===== V26.68 · Seguridad y portero')]
        b=[i for i,l in enumerate(L) if l.startswith("window.addEventListener('hashchange',()=>{if(!ptCanSee()")]
        assert len(a)==1 and len(b)==1 and a[0]<b[0],(p,a,b)
        L[a[0]:b[0]+1]=['/* Portero y seguridad (SeguridadRave): no forma parte de las demos. */']
        t='\n'.join(L); n0=len(t)
        def rep(pat,new,flags=0):
            global t
            t,k=re.subn(pat,new,t,flags=flags); return k
        k=[]
        k.append(rep(r"\['seguridad','[^']*'\],?",""))
        k.append(rep(r"security:'[^']*',security_alarm:'[^']*',",""))
        k.append(rep(r",\n\s*\['portero','[^']*','Portero y seguridad','[^']*','[^']*'\]\];",'];'))
        k.append(rep(r' Portero y seguridad: siempre opcional\.',''))
        open(p,'w',encoding='utf-8',errors='surrogateescape').write(t)
        res.append((os.path.relpath(p,root),n0-len(t),k))
print(os.path.basename(root.rstrip('/')),res)
