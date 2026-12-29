"""The Song on Repeat in Your Headphones the Longest - one line, 139 chars (limit 200)."""
import os
TEXT="Taylor, All Too Well (10 Minute Version) has looped 412 times since May, always rewound to the scarf at his sister's house. I'm the sister."
def main():
 assert 1<=len(TEXT)<=200
 for out in ("/output",os.path.join(os.getcwd(),"output")):
  try:
   os.makedirs(out,exist_ok=True); open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT); print(len(TEXT)); return
  except OSError: continue
 raise SystemExit("no output")
if __name__=="__main__": main()
