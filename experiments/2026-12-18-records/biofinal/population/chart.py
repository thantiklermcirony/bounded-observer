"""Exploratory sensitivity plot. GPL-3.0-only."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import pandas as pd,numpy as np
root=Path(__file__).resolve().parent
t=pd.read_csv(root/'sensitivity.csv').query("dataset=='Portal'").set_index('weighting')
d=pd.read_csv(root/'mixture.csv').query("dataset=='Portal'").set_index('objective')
w=np.linspace(0,1,1001)
ink='#142d3d';teal='#007169';blue='#476b93';gold='#915825';muted='#415f6c'
f=plt.figure(figsize=(10.8,6.05),dpi=165)
ax=f.add_axes([.116,.253,.818,.49])
f.text(.072,.923,'PORTAL, ARIZONA      /      8,075 TAGGED RODENTS      /      24 PLOTS',color=teal,fontsize=10,weight='bold')
f.text(.072,.852,'The forecasts stayed fixed. The verdict changed.',family='DejaVu Serif',weight='bold',color=ink,fontsize=19)
f.text(.072,.799,'Error reduction from knowing whether a rodent had been seen before, as the scoring weights change.',fontsize=11,color=muted)
ax.set_xlim(0,1);ax.set_ylim(-11.45,5.92)
lo,hi=d.loc[['individual_gain','cohort_gain'],'fraction_per_start']
ax.axvspan(lo,hi,color='#f8ede0',zorder=0)
ax.axhline(0,color=ink,lw=1)
ax.grid(axis='y',color='#d4e1e3',lw=.6)
ax.set_xticks([0,.2,.4,.6,.8,1]);ax.set_xticklabels(['0','20%','40%','60%','80%','100%'])
ax.set_yticks([-10,-7.5,-5,-2.5,0,2.5,5]);ax.tick_params(length=0,pad=5,colors=muted)
for obj,col in [('individual_gain',teal),('cohort_gain',blue)]:
    ax.plot(w,((1-w)*t.loc['plots',obj]+w*t.loc['starts',obj])*1000,color=col,lw=2.5)
    v=d.loc[obj,'fraction_per_start']
    ax.scatter(v,0,s=42,color=col,zorder=4,edgecolor='white')
ax.text(.015,4.06,'Individual prediction',color=teal,weight='bold',fontsize=11)
ax.text(.015,2.28,'Break-even at 57.2%',color=teal,fontsize=10.5)
ax.text(.765,-6.2,'Group prediction',fontsize=11,weight='bold',color=blue,ha='center')
ax.text(.765,-7.8,'Break-even at 97.5%',fontsize=10.5,color=blue,ha='center')
ax.text(.077,-8.55,'Both worse',fontsize=10.5,weight='bold',color=muted)
ax.text(.77,4.27,'Different winners',fontsize=10.5,weight='bold',color=gold,ha='center')
ax.set_ylabel('Squared error reduction × 1,000',fontsize=10.5,labelpad=10,color=ink)
for s in ax.spines.values():s.set_visible(False)
f.text(.116,.157,'Equal weight per plot',weight='bold',fontsize=10.5,color=ink)
f.text(.933,.157,'Equal weight per animal',weight='bold',fontsize=10.5,color=ink,ha='right')
f.text(.524,.157,'Weight on the per-animal score',ha='center',fontsize=10.4,color=muted)
f.text(.072,.083,'Positive values favour the two-rate forecast. Three removal plots with 47 tags together receive 12.5% of the plot score.',fontsize=9.25,color=muted)
f.text(.072,.042,'Source  •  Portal Project. Exploratory reweighting of held-out predictions of next-session detection. Disappearance need not mean death.',fontsize=9,color=muted)
f.savefig(root/'weights.png')
