# All times are frame numbers on the original timeline. Duplicate source frames for pauses.
cuts={8:[(560,636)],9:[],10:[(2043,2144)],11:[(2775,2944),(4276,4453)],12:[(1092,1185),(3038,3262),(5770,5959)],13:[(3062,3486)],14:[(1014,1203)],15:[(1719,1757),(4564,4611)],16:[(1379,1438),(2351,2402)]}
pauses={15:[(6606,138)]}
# Include the full width of any legacy scene wipe. A replaced shot never cuts back to the old art.
ranges={8:[(21.2,28.63),(64.52,80.28)],9:[(14.7,45.6),(57.31,130.55)],10:[(67.98,74.63),(160,178.99)],11:[(98,117.17),(122.34,142.54),(155.53,170.03)],12:[(47.50,101.27),(120.31,140.71),(160.64,192.4)],13:[(12.55,66.68),(79.83,116.7),(166.14,191.67),(195.41,215.57)],14:[(25.2,59.7),(59.7,104.1),(177.97,203.27)],15:[(58.47,88.81),(152.17,169.60),(188.71,220.37)],16:[(45.79,62.39),(77.91,116.59),(133.52,162.15)]}
def mapped(i,n):
 return n-sum(max(0,min(n,b)-a) for a,b in cuts[i])+sum(d for a,d in pauses.get(i,[]) if a<=n)
def spans(i):
 segments={}
 for u,v in ranges[i]:
  p=round(u*30);end=round(v*30)
  for a,b in cuts[i]+[(end,end)]:
   if p<min(a,end):segments[mapped(i,p)]=(mapped(i,min(a,end)),p)
   p=max(b,p)
 return segments
