from rivals import np,pd,scores,train,root
d=pd.read_csv(root/'currents.csv')
m=train(d.loc[:,'y10':].values/1000)
x=pd.read_csv(root/'scale_free.csv')
a=[];scores(a,x.loc[:,'t10':].values,'uncalibrated',[(i,0) for i in x.file],m)
g=pd.DataFrame(a).groupby('unit').mean(numeric_only=True).drop(columns=['protocol','flat'])
g.to_csv(root/'scale_free_scores.csv')
print(pd.DataFrame({'mean':g.mean(),'pair wins':g.gt(g.pair,axis=0).sum(),'median':g.median()}).round(6))
