"""Populate the offline page without a numerical fit."""
from ready import schedule
from timing import adjusted


def samples():
    rows=[]
    for i in range(201):
        p,w=schedule(i/5000)
        rows.append([p,*w,*[adjusted(p,n) for n in (50,100,200,500,1000)]])
    return {'rows':rows}
