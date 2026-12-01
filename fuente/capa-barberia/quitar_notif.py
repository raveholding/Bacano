import sys,re,os
root=sys.argv[1]
tot={}
def sub(t,name,pat,new,flags=0):
    t2,n=re.subn(pat,new,t,flags=flags)
    if n: tot[name]=tot.get(name,0)+n
    return t2
for dp,dn,fn in os.walk(root):
    if '.git' in dp.split(os.sep) or 'node_modules' in dp: continue
    for f in fn:
        if not f.endswith(('.html','.js')): continue
        p=os.path.join(dp,f)
        try: t=open(p,encoding='utf-8').read()
        except: continue
        o=t
        # panel "Cobros / transferencias"
        t=sub(t,'cobros-check',r"<label><input type=\"checkbox\" data-o=\"notif\"'\+\(opt\.notif\?' checked':''\)\+'> 🔔 Notificación en el equipo</label>","")
        t=sub(t,'cobros-fn',r"function notify\(title,body\)\{try\{if\(opt\.notif&&.*?setTimeout\(\(\)=>n\.close\(\),12000\);\}\}catch\(e\)\{\}\}","function notify(){}",re.S)
        t=sub(t,'cobros-perm',r"\n  if\(o==='notif'&&e\.target\.checked&&'Notification' in W.*?\);return;\}","",re.S)
        t=sub(t,'cobros-txt',r"Te avisamos por voz y con una notificación apenas","Te avisamos por voz apenas")
        # portero
        t=sub(t,'portero-check',r"\n\s*<label class=\"chk\"><input type=\"checkbox\" id=\"ptd-not\"[^>]*> Notificación del equipo cuando el sistema está en segundo plano</label>","")
        t=sub(t,'portero-val',r",notif:\$\('#ptd-not'\)\.checked",",notif:false")
        t=sub(t,'portero-perm',r"if\(d\.notif&&typeof Notification!=='undefined'&&Notification\.permission!=='granted'\)\{Notification\.requestPermission\(\).*?\.catch\(fin\);\}else fin\(\);","fin();",re.S)
        t=sub(t,'portero-fn',r"function ptNotify\(a\)\{if\(!document\.hidden.*?\}catch\(e\)\{\}\}","function ptNotify(){}",re.S)
        t=sub(t,'portero-ayuda',r"[ \t]*· con la pestaña en segundo plano, notificación del equipo \(si se habilitó en ese equipo\);\s*","")
        if t!=o: open(p,'w',encoding='utf-8').write(t)
print(os.path.basename(root.rstrip('/')),tot)
