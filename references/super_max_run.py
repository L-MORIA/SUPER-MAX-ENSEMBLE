1|#!/usr/bin/env python
2|"""SUPER MAX 3x3+1 — run 9+1 workers + primary/fallback arbiter"""
3|import json, subprocess, sys, time, urllib.request
4|
5|LMS = os.path.join(os.path.expanduser("~"), ".lmstudio", "bin", "lms.exe")
6|LM_API = "http://localhost:1234/v1"
7|OLLAMA_API = "http://localhost:11434/api/generate"
8|
9|# Режимы: normal, full (с 122B), offline (локальные + 122B арбитр)
10|MODE = "normal"
11|if "--full" in sys.argv: MODE = "full"; sys.argv.remove("--full")
12|if "--offline" in sys.argv: MODE = "offline"; sys.argv.remove("--offline")
13|
14|TASK = sys.argv[1] if len(sys.argv) > 1 else "Write a Python function to check if a string is a palindrome."
15|
16|WORKERS = {
17|    "normal": [("A","openai/gpt-oss-120b","GPT-OSS 120B","lm"),("B","qwen3.6-35b-a3b-claude-4.7-opus-reasoning-distilled@q5_k_m","Qwen3.6-Claude4.7","lm"),("C","qwen3-coder-next-ud","Qwen3-Coder-Next","lm"),("F","glm-4.7:cloud","GLM 4.7 756B","ol"),("G","qwen3-coder:480b-cloud","Qwen3-Coder 480B","ol"),("H","minimax-m3:cloud","MiniMax M3","ol"),("D","deepseek-v4-flash-free","DeepSeek V4 Flash","oc"),("E","big-pickle","Big Pickle","oc"),("I","mimo-v2.5-free","Mimo V2.5","oc")],
18|    "full": [("A","openai/gpt-oss-120b","GPT-OSS 120B","lm"),("B","qwen3.6-35b-a3b-claude-4.7-opus-reasoning-distilled@q5_k_m","Qwen3.6-Claude4.7","lm"),("C","qwen3-coder-next-ud","Qwen3-Coder-Next","lm"),("J","qwen3.5-122b-a10b-abliterated-v1-i1","Qwen3.5-122B-abliterated","lm"),("F","glm-4.7:cloud","GLM 4.7 756B","ol"),("G","qwen3-coder:480b-cloud","Qwen3-Coder 480B","ol"),("H","minimax-m3:cloud","MiniMax M3","ol"),("D","deepseek-v4-flash-free","DeepSeek V4 Flash","oc"),("E","big-pickle","Big Pickle","oc"),("I","mimo-v2.5-free","Mimo V2.5","oc")],
19|    "offline": [("A","openai/gpt-oss-120b","GPT-OSS 120B","lm"),("B","qwen3.6-35b-a3b-claude-4.7-opus-reasoning-distilled@q5_k_m","Qwen3.6-Claude4.7","lm"),("C","qwen3-coder-next-ud","Qwen3-Coder-Next","lm")],
20|}
21|
22|ARBITER_CLOUD = "nemotron-3-ultra-free"
23|ARBITER_FALLBACK = "qwen3.5-122b-a10b-abliterated-v1-i1"
24|
25|def qlm(m,t):
26|    p=json.dumps({"model":m,"messages":[{"role":"user","content":t}],"max_tokens":800,"temperature":0.3}).encode()
27|    r=urllib.request.Request(f"{LM_API}/chat/completions",data=p,headers={"Content-Type":"application/json"})
28|    with urllib.request.urlopen(r,timeout=300) as resp:
29|        return json.loads(resp.read())["choices"][0]["message"].get("content","")
30|
31|def qoll(m,t):
32|    p=json.dumps({"model":m,"prompt":t,"stream":False}).encode()
33|    r=urllib.request.Request(OLLAMA_API,data=p,headers={"Content-Type":"application/json"})
34|    with urllib.request.urlopen(r,timeout=120) as resp:
35|        return json.loads(resp.read()).get("response","")
36|
37|results={}
38|ts=time.time()
39|
40|for l,m,n,p in WORKERS[MODE]:
41|    subprocess.run([LMS,"unload","--all"],capture_output=True);time.sleep(1)
42|    t0=time.time()
43|    if p=="ol": c=qoll(m,TASK)
44|    elif p=="oc":
45|        r=subprocess.run(["hermes","chat","-q",TASK,"--provider","opencode-zen","-m",m],capture_output=True,text=True,timeout=120)
46|        c=r.stdout
47|    else:
48|        if l=="A" or l=="J":
49|            try: qlm(m,"warmup",60)
50|            except: pass
51|        else:
52|            subprocess.run([LMS,"load",m],capture_output=True,timeout=180)
53|        c=qlm(m,TASK)
54|    results[l]=(n,p,f"{time.time()-t0:.1f}s",len(c),c[:300])
55|    print(f"[{l}] {n}: {time.time()-t0:.1f}s {len(c)}c")
56|
57|# Arbiter
58|print(f"\nArbiter: {ARBITER_CLOUD}...",end=" ",flush=True)
59|try:
60|    t0=time.time()
61|    ap="Evaluate coding solutions:\n"+("\n".join([f"{l}: {results[l][4]}" for l in results]))
62|    r=subprocess.run(["hermes","chat","-q",ap,"--provider","opencode-zen","-m",ARBITER_CLOUD],capture_output=True,text=True,timeout=150)
63|    print(f"{time.time()-t0:.1f}s")
64|    arb_out=r.stdout
65|except:
66|    print(f"Cloud arbiter unavailable. Fallback to {ARBITER_FALLBACK}...")
67|    t0=time.time()
68|    subprocess.run([LMS,"load",ARBITER_FALLBACK],capture_output=True,timeout=180)
69|    ap="Evaluate coding solutions:\n"+("\n".join([f"{l}: {results[l][4]}" for l in results]))
70|    c=qlm(ARBITER_FALLBACK,ap+"\nVERDICT: A/B/C... REASONING: 3 sentences")
71|    arb_out=c
72|    print(f"{time.time()-t0:.1f}s")
73|
74|# Final table
75|print("\n"+"="*80+"\n  SUPER MAX "+MODE.upper()+" — RESULTS\n"+"="*80)
76|print(f"{'#':3s} {'MODEL':35s} {'PROV':10s} {'TIME':8s} {'CHARS':6s}")
77|for l in [k for k in "ABCDEFGHIJ" if k in results]:
78|    print(f"  {l:3s} {results[l][0]:35s} {results[l][1]:10s} {results[l][2]:>8s} {str(results[l][3]):>6s}")
79|
80|# Arbiter verdict
81|for marker in ["VERDICT","RATING","WINNER","REASONING"]:
82|    idx=arb_out.find(marker)
83|    if idx>0: print(f"\n{arb_out[idx:idx+500]}"); break
84|else:
85|    print(f"\nArbiter output: {arb_out[-500:]}")
86|
87|print(f"\nTotal: {time.time()-ts:.0f}s ({MODE} mode)")
88|subprocess.run([LMS,"unload","--all"],capture_output=True)
89|