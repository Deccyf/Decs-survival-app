# splits the list of pictures into even shares
import json,sys
J=json.load(open('jobs.json'));K=json.load(open('studio/all.json'));o=J.get('only');K=[k for k in K if not o or k[1] in o];n=J['shards']
if len(sys.argv)<2: print(json.dumps(list(range(n))))
else: [print(m,k) for m,k in K[int(sys.argv[1])::n]]
