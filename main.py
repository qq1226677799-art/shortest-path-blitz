import sys, heapq, os
def solve():
    i=os.listdir('/input')[0]
    d=list(map(int,open('/input/'+i,'rb').read().split()))
    if not d: return
    it=iter(d); N=next(it); M=next(it); Q=next(it)
    adj=[[] for _ in range(N)]
    for _ in range(M):
        u=next(it); v=next(it); w=next(it)
        if 0<=u<N and 0<=v<N: adj[u].append((v,w))
    qs=[(next(it),next(it)) for _ in range(Q)]
    bysrc={}
    for qi,(s,t) in enumerate(qs): bysrc.setdefault(s,[]).append((qi,t))
    ans=[-1]*Q; INF=10**18
    for s,ql in bysrc.items():
        need={t for _,t in ql}; dist=[INF]*N; dist[s]=0; pq=[(0,s)]; got=0
        while pq:
            du,u=heapq.heappop(pq)
            if du!=dist[u]: continue
            if u in need:
                got+=1
                if got==len(need): break
            for v,w in adj[u]:
                nd=du+w
                if nd<dist[v]: dist[v]=nd; heapq.heappush(pq,(nd,v))
        for qi,t in ql:
            ans[qi]=dist[t] if 0<=t<N and dist[t]!=INF else -1
    open('/output/'+i[:-3]+'.out','w').write('\n'.join(map(str,ans))+'\n')
if __name__=='__main__': solve()
