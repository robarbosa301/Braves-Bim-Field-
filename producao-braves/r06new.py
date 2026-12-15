from art import *
from scenes import *
import isoscenes
def r06(T):
    E=Page(0.1,24.0,"FOSSA × POÇO",[isoscenes.scene_fossa(T,0.1,24.0)]+isoscenes.labels_fossa(T))
    D=Page(24.0,27.4,"APROVAÇÃO E REGULARIZAÇÃO",[
      icon(T('aprovação'),(700,540),"aprov",380),tag(T('aprovação'),(700,860),"APROVAÇÃO",70,WHITE,BLACK),
      icon(T('regularização'),(1500,540),"norma",380),tag(T('regularização'),(1500,860),"REGULARIZAÇÃO",70,WHITE,BLACK),
      text(T('setor'),(1080,280),"SETOR DE ANÁLISE",90,WHITE,anchor="mm")])
    return Scene([E,D])
