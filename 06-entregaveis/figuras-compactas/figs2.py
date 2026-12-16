import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, openpyxl
from matplotlib.patches import Patch
OUT='/tmp/claude-0/s/575521320198/scratchpad/c/'
PINK='#e84c8c';YEL='#f6c744';GRAY='#9e9e9e';BLUE='#4a6fb5'
plt.rcParams['font.family']='DejaVu Sans'
FS=6.8
def clean(ax):
    for sp in ['top','right','left','bottom']: ax.spines[sp].set_visible(False)
    ax.set_xticks([]);ax.set_yticks([])
W=3.15;H=1.8
# Fig 1
segs=[('Mid-Market',64,39,'39 (R$ 85 mil/ano)','62% já saíram'),('SMB',28,20,'20 (R$ 34 mil/ano)','75% já saíram'),('Enterprise',100,22,'22 (R$ 64 mil/ano)','27% já saíram')]
fig,ax=plt.subplots(figsize=(W,H),dpi=300);y=0
for n,e,l,lt,d in segs:
    ax.barh(y,e,color=YEL,height=.36);ax.text(e+2,y,f'{e} entram',va='center',fontsize=FS)
    ax.barh(y-.4,l,color=PINK,height=.36);ax.text(l+2,y-.4,lt,va='center',fontsize=FS,fontweight='bold' if n=='Mid-Market' else 'normal')
    ax.text(-3,y-.1,n,ha='right',va='center',fontsize=FS+1,fontweight='bold');ax.text(-3,y-.5,d,ha='right',va='center',fontsize=FS-1.2,color='#555')
    y-=1.3
ax.set_xlim(0,175);ax.set_ylim(y+.5,.4);clean(ax)
plt.subplots_adjust(left=.27,right=.99,top=.98,bottom=.02);plt.savefig(OUT+'f1.png');plt.close()
# Fig 2
fac=[('Hábito: mais de 10 ações por semana (310)',91,18,'com hábito','sem hábito'),
('Bom primeiro resultado, sem hábito (223)',15,19,'com resultado','sem resultado'),
('Gerente de sucesso (CSM) na conta (350)',37,39,'com CSM','sem CSM'),
('Resposta errada reportada (310)',21,47,'reportaram','não reportaram')]
fig,ax=plt.subplots(figsize=(W,H),dpi=300);y=0
for t,a,b,la,lb in fac:
    ax.text(0,y+.42,t,fontsize=FS,fontweight='bold',va='bottom')
    ax.barh(y,a,color=PINK,height=.36);ax.text(a+1.5,y,f'{a} {la}',va='center',fontsize=FS-.3)
    ax.barh(y-.4,b,color=YEL,height=.36);ax.text(b+1.5,y-.4,f'{b} {lb}',va='center',fontsize=FS-.3)
    y-=1.75
ax.set_xlim(0,130);ax.set_ylim(y+.75,1.0);clean(ax)
plt.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01);plt.savefig(OUT+'f2.png');plt.close()
# Fig 3 (5 painéis)
cols=[('Mid-Market',PINK),('SMB',YEL),('Enterprise',GRAY)]
rows=[('Retenção na\nsemana 8',[38.4,27.2,77.9],['38%','27%','78%']),
('Saídas nas 4\nprimeiras semanas',[69,83,31],['69%','83%','31%']),
('Usuários novos\npor mês',[21.5,9.2,33.2],['21,5','9,2','33,2']),
('Receita mensal\nem risco',[35.1,21.6,0],['R$ 35 mil','R$ 22 mil','zero']),
('Perda esperada\nem 90 dias',[39,20,22],['39 usuários','20','22'])]
fig,axs=plt.subplots(1,5,figsize=(6.5,1.55),dpi=300)
for ax,(t,v,l) in zip(axs,rows):
    mx=max(v)
    for i,(k,c) in enumerate(cols):
        ax.bar(i,v[i],color=c,width=.7);ax.text(i,v[i]+mx*.03,l[i],ha='center',va='bottom',fontsize=FS-.8)
    ax.set_ylim(0,mx*1.3);ax.set_xlim(-.6,2.6);clean(ax);ax.set_title(t,fontsize=FS,fontweight='bold',pad=3)
fig.legend(handles=[Patch(color=c,label=k) for k,c in cols],loc='lower center',ncol=3,frameon=False,fontsize=FS)
plt.subplots_adjust(left=.01,right=.99,top=.80,bottom=.13,wspace=.12);plt.savefig(OUT+'f3.png');plt.close()
# Fig 4 curva
w=openpyxl.load_workbook('/home/user/enter-case/06-entregaveis/shift-copilot-planilha-v1.xlsx',data_only=True)['Modelo']
xs=[w.cell(r,1).value for r in range(67,88)];h=[w.cell(r,2).value*100 for r in range(67,88)];m=[w.cell(r,3).value*100 for r in range(67,88)]
fig,ax=plt.subplots(figsize=(W,1.6),dpi=300)
ax.plot(xs,h,color=BLUE,lw=1.4,label='Hoje');ax.plot(xs,m,color=PINK,lw=1.4,ls='--',label='Meta')
ax.fill_between(xs,h,m,where=[x>=0 for x in xs],color=PINK,alpha=.12)
ax.plot([8],[h[8]],'o',color=BLUE,ms=3);ax.plot([8],[m[8]],'o',color=PINK,ms=3)
ax.annotate('Meta: 46,0%',(8,m[8]),(10,64),fontsize=FS,color=PINK,fontweight='bold',arrowprops=dict(arrowstyle='-',color=PINK,lw=.6))
ax.annotate('Hoje: 38,4%',(8,h[8]),(10,20),fontsize=FS,color=BLUE,fontweight='bold',arrowprops=dict(arrowstyle='-',color=BLUE,lw=.6))
ax.set_ylim(0,100);ax.set_xlim(0,20);ax.set_xticks(range(0,21,4));ax.set_yticks([0,25,50,75,100]);ax.set_yticklabels([f'{t}%' for t in [0,25,50,75,100]])
ax.tick_params(labelsize=FS-.5,length=2);ax.set_xlabel('Semanas desde a entrada',fontsize=FS-.5)
for sp in ['top','right']: ax.spines[sp].set_visible(False)
ax.grid(axis='y',color='#ddd',lw=.4);ax.legend(frameon=False,fontsize=FS,loc='upper right')
plt.subplots_adjust(left=.12,right=.98,top=.97,bottom=.19);plt.savefig(OUT+'f4.png');plt.close()
# Fig 5 valor
fig,ax=plt.subplots(figsize=(W,1.6),dpi=300)
lab=['Perda esperada\nsem a aposta','Otimista','Meta','Conservador'];val=[85.8,12.7,8.9,4.2]
tx=['R$ 85 mil/ano','R$ 12,7 mil (18%)','R$ 9 mil (12%)','R$ 4,2 mil (6%)'];cl=[GRAY,'#f4b6d0',PINK,'#f4b6d0']
for i,(v,c,t) in enumerate(zip(val,cl,tx)):
    ax.barh(-i,v,color=c,height=.6);ax.text(v+2,-i,t,va='center',fontsize=FS,fontweight='bold' if lab[i]=='Meta' else 'normal')
ax.set_yticks([-i for i in range(4)]);ax.set_yticklabels(lab,fontsize=FS);ax.set_xticks([]);ax.set_xlim(0,130)
for sp in ['top','right','bottom']: ax.spines[sp].set_visible(False)
ax.tick_params(length=0)
plt.subplots_adjust(left=.27,right=.99,top=.98,bottom=.02);plt.savefig(OUT+'f5.png');plt.close()
# Fig 6 contrapesos
cp=[('1º resultado útil\naté o dia 7',50,45,'50 em cada 100','recuar < 45',60),
('Funções por\nusuário novo',4.5,4,'4,5 funções','recuar < 4',6),
('Retenção SMB\nna semana 8',27,22,'27 em cada 100','recuar < 22',36)]
fig,axs=plt.subplots(3,1,figsize=(W,1.5),dpi=300)
for ax,(t,v,lim,vt,lt,mx) in zip(axs,cp):
    ax.barh(0,lim,color='#fde0ea',height=.9);ax.barh(0,v,color=PINK,height=.45)
    ax.axvline(lim,color='#b5124f',ls='--',lw=.8)
    ax.text(v+mx*.02,0,vt,va='center',fontsize=FS,fontweight='bold');ax.text(lim-mx*.01,.42,lt,ha='right',va='bottom',fontsize=FS-1.3,color='#b5124f')
    ax.set_xlim(0,mx*1.5);ax.set_ylim(-.5,.8);clean(ax);ax.text(-.03,0,t,transform=ax.get_yaxis_transform(),ha='right',va='center',fontsize=FS-.5,fontweight='bold')
plt.subplots_adjust(left=.30,right=.99,top=.99,bottom=.01,hspace=.15);plt.savefig(OUT+'f6.png');plt.close()
print('ok')
