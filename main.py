from os import getenv,listdir
from re import findall
i=getenv("MAKEFUN_INPUT_DIR","/input");o=getenv("MAKEFUN_OUTPUT_DIR","/output");n=listdir(i)[0]
open(o+"/"+n[:-3]+".out","w").write(str(sum(map(int,findall(r"took=(\d{1,30})ms",open(i+"/"+n).read())))))
