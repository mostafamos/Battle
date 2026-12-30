# Source and destination time anchors, in tenths of seconds. All represent whole frames and samples.
cuts=[(0,0),(605,544),(820,759),(1085,1001),(1295,1211),(1804,1666),(1950,1790)]
pieces=[(a,b,c,d) for (a,c),(b,d) in zip(cuts,cuts[1:])]
assert all(b>a and b-a>=d-c>0 for a,b,c,d in pieces)
