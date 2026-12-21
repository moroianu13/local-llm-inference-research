from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator
from weasyprint import HTML
import mistune, re, json
P=Path(__file__).resolve().parent
# Figures reconstructed from pinned GitHub aggregate summary and audited ABCODE data.
# Original figure-generation code, MIT license.
D=json.loads((P/'figure-data.json').read_text(encoding='utf-8'))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'consumer-llm-v1.0','axes.labelcolor':'#263746','text.color':'#263746','xtick.color':'#526371','ytick.color':'#263746'})
A='#38506b'; B='#087c85'
def save(fig,n):
    fig.savefig(P/f'fig{n}.svg',bbox_inches='tight',pad_inches=.12,metadata={'Date':None}); plt.close(fig)
def axsetup(ax, xlabel):
    ax.set_xlabel(xlabel);ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
fig,ax=plt.subplots(figsize=(8,1.8)); vals=np.array(D['ab4k']['ratios']); lo=np.array(D['ab4k']['lower']); hi=np.array(D['ab4k']['upper']); ax.errorbar(vals,[1,0],xerr=[vals-lo,hi-vals],fmt='o',color=B,capsize=4,lw=2);ax.axvline(1,ls='--',color='gray');ax.set_yticks([1,0],['Uncached','Warm repeat']);ax.set_xlim(.85,2.55);ax.set_ylim(-.5,1.5);axsetup(ax,'Geometric mean B/A throughput ratio (×)');
for i in range(2): ax.text(hi[i]+.045,1-i,f'{vals[i]:.3f} [{lo[i]:.3f}, {hi[i]:.3f}]',va='center',fontsize=9)
save(fig,1)
ids=D['ab4k']['prompt_ids']; cold=D['ab4k']['uncached_prompt_ratios']; warm=D['ab4k']['warm_prompt_ratios'];fig,ax=plt.subplots(figsize=(8,3.8)); y=np.arange(10)
for i in y: ax.plot([cold[i],warm[i]],[i,i],color='#bbc5cb',zorder=1)
ax.scatter(cold,y,facecolors='white',edgecolors=A,label='Uncached',zorder=2);ax.scatter(warm,y,marker='s',color=B,label='Warm repeat',zorder=3);ax.axvline(1,ls='--',color='gray');ax.set_yticks(y,ids);ax.invert_yaxis();ax.set_xlim(.9,2.7);ax.legend(loc='lower right',frameon=False);axsetup(ax,'Geometric mean B/A throughput ratio (×)');save(fig,2)
labels=D['ab4k']['arm_order']; data=D['ab4k']['median_q1_q3']
for n,rows,xlab,xmax,prec in zip([3,4,5],data,['End-to-end throughput (tokens/s)','Request duration (s)','Estimated GPU-board energy (J/token)'],[440,10.6,1.75],[1,2,3]):
    fig,ax=plt.subplots(figsize=(8,2.1));
    for i,(v,l,h) in enumerate(rows):
        c=A if i%2==0 else B;ax.errorbar(v,i,xerr=[[v-l],[h-v]],fmt='o' if i%2==0 else 's',mfc='white' if i%2==0 else c,mec=c,color=c,capsize=3,lw=2.5);ax.text(h+.025*xmax,i,f'{v:.{prec}f} [{l:.{prec}f}, {h:.{prec}f}]',va='center',fontsize=8.5)
    ax.set_yticks(range(4),labels);ax.invert_yaxis();ax.set_xlim(0,xmax);axsetup(ax,xlab);save(fig,n)
suites=['HumanEval+ (n=164)','MBPP+ (n=378)'];a=np.array(D['abcode']['A_pass'])/D['abcode']['tasks']*100;b=np.array(D['abcode']['B_pass'])/D['abcode']['tasks']*100
fig,ax=plt.subplots(figsize=(8,2.2)); y=np.arange(2);ax.barh(y-.17,a,.29,color=A,label='A · Native');ax.barh(y+.17,b,.29,color=B,label='B · DFlash2');ax.set_yticks(y,suites);ax.invert_yaxis();ax.set_xlim(0,114);ax.set_xticks(range(0,101,20));axsetup(ax,'Strict base-and-plus pass@1 (%)');
for i in y:
 for off,v in [(-.17,a[i]),(.17,b[i])]: ax.text(v+1,i+off,f'{v:.2f}%',va='center',fontsize=9)
ax.legend(loc='lower right',frameon=False,fontsize=9);save(fig,6)
fig,ax=plt.subplots(figsize=(8,1.9));v=b-a;l=np.array(D['abcode']['lower_pp']);h=np.array(D['abcode']['upper_pp']);ax.errorbar(v,[1,0],xerr=[v-l,h-v],fmt='o',color=B,capsize=4,lw=2);ax.axvline(0,ls='--',color='gray');ax.set_yticks([1,0],suites);ax.set_xlim(-4.3,9.3);ax.set_ylim(-.5,1.5);axsetup(ax,'B − A strict pass@1 (percentage points)');
for i,p in enumerate(D['abcode']['holm_p']): ax.text(h[i]+.2,1-i,f'{v[i]:+.2f} pp\nHolm p={p:.3f}',va='center',fontsize=8.5)
save(fig,7)
fig,ax=plt.subplots(figsize=(8,1.9));y=np.arange(2);aa=D['abcode']['A_only'];bb=D['abcode']['B_only'];ax.barh(y,[-x for x in aa],height=.36,color=A,label='A only');ax.barh(y,bb,height=.36,color=B,label='B only');ax.axvline(0,color='#536574');ax.set_yticks(y,suites);ax.invert_yaxis();ax.set_xlim(-26,30);ax.set_xticks([-20,-10,0,10,20]);ax.set_xticklabels(['20','10','0','10','20']);axsetup(ax,'Discordant matched tasks (count)');
for i in y: ax.text(-aa[i]-.7,i,str(aa[i]),va='center',ha='right');ax.text(bb[i]+.7,i,str(bb[i]),va='center')
ax.legend(loc='upper right',frameon=False,fontsize=9);save(fig,8)
md=(P/'paper.md').read_text(encoding='utf-8'); render=mistune.create_markdown(plugins=['table']); body=render(md); body=re.sub(r'<p><img src="(fig\d+\.svg)" alt="([^"]*)"\s*/?></p>\s*<p><em>(.*?)</em></p>',r'<figure><img src="\1" alt="\2"><figcaption>\3</figcaption></figure>',body,flags=re.S)
css='''@page {size:A4;margin:18mm 17mm 17mm;@top-left{content:"LOCAL LLM CONSUMER HARDWARE BENCHMARK";font:8pt sans-serif;color:#667785;}@top-right{content:"VERSION 1.0";font:8pt sans-serif;color:#667785;}@bottom-left{content:"ADRIAN MOROIANU  /  DECEMBER 2026";font:8pt sans-serif;color:#667785;}@bottom-right{content:counter(page) " / " counter(pages);font:8pt sans-serif;color:#667785;}} @page:first{@top-left{content:none;}@top-right{content:none;}} body{font:10.4pt/1.45 "DejaVu Serif",serif;color:#192936;}h1,h2,h3,table,figcaption{font-family:"DejaVu Sans",sans-serif;}h1{font-size:23pt;line-height:1.13;color:#172d40;margin:0 0 5mm;border-top:3pt solid #087c85;padding-top:5mm;}h2{font-size:15pt;line-height:1.2;color:#172d40;margin:5mm 0 2.5mm;break-after:avoid;}h3{font-size:11.5pt;color:#294d60;margin:4mm 0 2mm;break-after:avoid;}p{margin:0 0 3mm;orphans:3;widows:3;overflow-wrap:anywhere;}table{border-collapse:collapse;width:100%;font-size:8.6pt;line-height:1.3;margin:2.5mm 0 4mm;break-inside:avoid;}th{background:#294d60;color:white;text-align:left;}td,th{padding:1.7mm 1.3mm;vertical-align:top;overflow-wrap:anywhere;}td{border-bottom:.5pt solid #dce5e9;}tr:nth-child(even){background:#f3f7f8;}figure{break-inside:avoid;margin:3mm 0 4mm;}figure img{width:100%;display:block;}figcaption{font-size:8.7pt;color:#465968;line-height:1.35;margin-top:1.5mm;}a{color:#0c6070;text-decoration:none;overflow-wrap:anywhere;}code{font:8pt monospace;overflow-wrap:anywhere;}li{margin-bottom:1mm;}hr{border:0;border-top:1px solid #dce5e9;}'''
HTML(string='<!doctype html><html lang="en"><meta charset="utf-8"><title>Throughput and coding correctness of speculative local LLM inference on consumer hardware</title><meta name="author" content="Adrian Moroianu"><style>'+css+'</style><body>'+body+'</body></html>',base_url=str(P)).write_pdf(P/'consumer-llm-manuscript-v1.0.pdf')
