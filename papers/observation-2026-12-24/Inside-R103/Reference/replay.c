/* Independent check of the slice lower bound. C99. Compile with cc -O3 replay.c -o replay. */
#ifdef BARE
#define assert(c) if(!(c))return -1
typedef long long int64_t;
#else
#include <stdint.h>
#include <stdio.h>
#include <assert.h>
#endif
#define N 400
#define INF 10000000
#define M 60000
#define T 50000
#define MAX 20002
static int dp[N+1][MAX], prev[MAX];
static int64_t z[N+1];
static const int weights[]={137261268,117115317,97058374,50470355,42969574,11416349,1531971};
int answer(void){
    for(int i=0;i<=N;i++){
        int64_t a=2*i-N,b=N;
        z[i]=(5*b*b*b+2*a*b*b+3*a*a*a)*M/(10*b*b*b);
    }
    prev[0]=INF;
    for(int r=1;r<MAX;r++) prev[r]=1;
    int s=0;
    for(int l=0;l<7;l++){
        int64_t h=weights[l];
        s+=2*h;
        int R=s/T+1;
        assert(R<MAX);
        static int grid[MAX]; int size=0;
        for(int r=1;r<=R;r++){
            if(l==6 ? (r==(s-834792647+T-1)/T) :
               (r<=1760 || (r<=4000 && r%10==0) || r%50==0 || r==R))
              grid[size++]=r;
        }
        assert(size>0);
        for(int i=0;i<size;i++){dp[0][i]=0; dp[1][i]=1;}
        for(int k=2;k<=N;k++){
            int64_t y=z[k-1];
            for(int i=0;i<size;i++)dp[k][i]=INF;
            for(int j=0;j<k;j++){
                int64_t x=z[j], v=(M-x)*y;
                int64_t a=(x*y+(M-x)*(M-y)-2*v)*h;
                int64_t b=v*T;
                int delta=a/b+(a%b>0);
                for(int i=0;i<size;i++){
                    int budget=grid[i]+delta;
                    if(budget<=0)continue;
                    int cost=dp[j][i]+(budget>=MAX?1:prev[budget]);
                    if(cost<dp[k][i])dp[k][i]=cost;
                }
            }
        }
        if(l==6)return dp[N][0];
        for(int r=1,i=0;r<MAX;r++){
            if(r>R)prev[r]=1;
            else {
                while(grid[i]<r)i++;
                prev[r]=dp[N][i];
            }
        }
    }
    return 1;
}
#ifndef BARE
int main(void){
 int k=answer();
 printf("Lower certificate %d levels.\n",k);
 return k!=10061;
}
#endif
