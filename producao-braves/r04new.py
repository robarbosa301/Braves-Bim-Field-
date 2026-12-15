from art import *
from scenes import *
import isoscenes
def r04(T):
    A=Page(0.1,12.4,"ZONEAMENTO",[isoscenes.scene_zon(T,0.1)]+isoscenes.labels_zon(T))
    B=Page(12.4,26.4,"MAGALHÃES BARATA",[isoscenes.scene_mag(T,12.4)]+isoscenes.labels_mag(T))
    return Scene([A,B])
