# splits the work into even shares: pictures, or clips when jobs.json names some
import json,sys
J=json.load(open('jobs.json'));n=J['shards']
if J.get('clips'): K=[('CLIP',c) for c in J['clips']]
else: K=json.load(open('studio/all.json'));o=J.get('only');K=[k for k in K if not o or k[1] in o]
if len(sys.argv)<2: print(json.dumps(list(range(n))))
else: [print(m,k) for m,k in K[int(sys.argv[1])::n]]
