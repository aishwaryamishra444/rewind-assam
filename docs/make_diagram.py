import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams["font.family"]="Liberation Serif"
fig,ax=plt.subplots(figsize=(9,5.2),dpi=200); ax.axis("off"); ax.set_xlim(0,100); ax.set_ylim(0,60)
def box(x,y,w,h,t,s,c):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.4",fc=c,ec="#333",lw=0.8))
    ax.text(x+w/2,y+h-2.2,t,ha="center",va="top",fontsize=10,weight="bold")
    ax.text(x+w/2,y+h-5.6,s,ha="center",va="top",fontsize=7.6,linespacing=1.3)
def arr(x1,y1,x2,y2,l=""):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="->",lw=1,color="#333"))
    if l: ax.text((x1+x2)/2,(y1+y2)/2+1,l,ha="center",fontsize=7,style="italic")
L="#eef3f8"; G="#eef7ee"; Y="#fdf6e3"; R="#f9ecec"
box(2,44,22,13,"Sources","Scanned Chitha/Jamabandi,\nmutation & partition orders,\nold + new map versions,\nDharitree digital entries",L)
box(30,44,22,13,"1. Document AI","OCR / layout for Assamese &\nBengali script; extracts\nproposed events with\nconfidence scores",Y)
box(58,44,22,13,"2. Dag lineage","Map overlay + area/name\nmatching proposes\nold→new dag links\n(splits & merges)",Y)
box(84,44,14,13,"Human gate","Lat Mandal /\nSupervisor\nKanungo\nconfirms",R)
box(30,24,50,13,"3. Event ledger (append-only, hash-chained)","Each event: type · order no. · effective date · entry date · source scan · grade\nNothing enters without human confirmation",G)
box(30,5,22,13,"4. Replay engine","Deterministic code:\nstate on date T =\nevents with effective\ndate ≤ T",G)
box(58,5,22,13,"5. Access layer (Track A)","DPDP consent artefact,\nlogging, fees, tribal-belt\nalert, sandbox first",L)
box(84,5,14,13,"Output","Record + map\nas on date,\nchain, grade,\n“Not certified”",L)
arr(24,50.5,30,50.5); arr(52,50.5,58,50.5); arr(80,50.5,84,50.5)
arr(91,44,70,37,"confirmed"); arr(41,24,41,18); arr(52,11.5,58,11.5); arr(80,11.5,84,11.5)
ax.text(50,1,"Software proposes, people confirm; the past state is computed, never generated.",ha="center",fontsize=8,style="italic")
plt.savefig("out/diagram.png",bbox_inches="tight"); print("ok")
