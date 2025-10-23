import math
import random


w_m = 100
h_m = 100
max_island_size=10
matrix = [[f" "for i in range(h_m)] for j in range(w_m)]
water=" "
island="▨"
def draw(matrix=matrix):
    for row in matrix:
        for element in row:
            print(element, end=' ')
        print()

def set_pix(xy,sim = island,matrix=matrix):

    try:
        if xy[0]>=0 and xy[1]>=0:
            matrix[round(xy[1])][round(xy[0])]=sim

    except:pass # скорее всего пиксель вышел за экран.
def get_pix(xy,sim = water,matrix=matrix):
    try:
        if xy[0]>=0 and xy[1]>=0:
            return matrix[round(xy[1])][round(xy[0])]==sim
        else:
            return water == sim

    except:return water==sim# скорее всего пиксель вышел за экран.

def draw_line(point1, point2,matrix=matrix,sim = island):
    pointer = point1
    angle = -math.atan2(point2[0] - point1[0], point2[1] - point1[1])
    while True:
        pointer[1] = pointer[1] + (0.1 * math.cos(angle))
        pointer[0] = pointer[0] + (-0.1 * math.sin(angle))
        set_pix(pointer,sim,matrix=matrix)
        if round(pointer[0]) == round(point2[0]) and round(pointer[1]) == round(point2[1]):
            break

def check_children(pos,matrix=matrix):
    children = []
    children.append(int(-get_pix([
        pos[0] + 1,
        pos[1] + 0], matrix=matrix)))
    children.append(int(-get_pix([
        pos[0] + 0,
        pos[1] + 1], matrix=matrix)))
    children.append(int(-get_pix([
        pos[0] + -1,
        pos[1] + 0], matrix=matrix)))
    children.append(int(-get_pix([
        pos[0] + 0,
        pos[1] + -1], matrix=matrix)))

    children.append(int(-get_pix([
        pos[0] + 1,
        pos[1] + -1], matrix=matrix)))
    children.append(int(-get_pix([
        pos[0] + -1,
        pos[1] + 1], matrix=matrix)))
    children.append(int(-get_pix([
        pos[0] + -1,
        pos[1] + -1], matrix=matrix)))
    children.append(int(-get_pix([
        pos[0] + 1,
        pos[1] + 1], matrix=matrix)))
    return sum(children)+8
def generate_island(pos):
    island_matrix=[[f" "for i in range(max_island_size)] for j in range(max_island_size)]
    for _ in range(10):
       set_pix([random.randint(0,max_island_size),random.randint(0,max_island_size)],matrix=island_matrix)
    for j, line in enumerate(island_matrix):
        for i, row in enumerate(line):
            if check_children([i,j],matrix=island_matrix) >=3:
                set_pix([i,j],matrix=island_matrix)
    for j, line in enumerate(island_matrix):
        for i, row in enumerate(line):
            if check_children([i,j],matrix=island_matrix) <3:
                set_pix([i,j],water,matrix=island_matrix)
    draw_line([0, 0], [max_island_size-1, 0], matrix=island_matrix,sim=water)
    draw_line([0, 0], [0, max_island_size-1], matrix=island_matrix,sim=water)
    draw_line([0, max_island_size-1], [max_island_size-1, max_island_size-1], matrix=island_matrix,sim=water)
    draw_line([max_island_size-1, 0], [max_island_size-1, max_island_size-1], matrix=island_matrix,sim=water)
    #draw(island_matrix)
    return island_matrix

def draw_matrix(pos,matrix1):
    for j, line in enumerate(matrix1):
        for i, row in enumerate(line):
            set_pix([i+pos[0],j+pos[1]],matrix1[j][i])

#for _ in range(random.randint(0,2)):

#print(check_children([0,0]))
for j in range(h_m//max_island_size):
    for i in range(w_m//max_island_size):
        draw_matrix([i*(w_m//max_island_size),j*(h_m//max_island_size)],generate_island([0,0]))
for _ in range(10):
    for j, line in enumerate(matrix):
            for i, row in enumerate(line):
                if check_children([i,j]) <3:
                    set_pix([i,j],water)
chest_pos=[]
while True:

    i = random.randint(0, w_m)
    j=random.randint(0,h_m)
    if check_children([i,j]) ==8:
                    print([i,j])
                    set_pix([i,j],"X")
                    chest_pos=[i,j]
                    break

people_pos=[]

while True:

    i = random.randint(0, w_m)
    j=random.randint(0,h_m)
    if check_children([i,j]) ==8 and matrix[j][i]!="X":
                    print([i,j])
                    set_pix([i,j],"O")
                    people_pos=[i,j]
                    break
#spawn_pos=people_pos.copy()
score=0
see_radius=100
trail=[]
while people_pos!=chest_pos:





    walked=False

    if people_pos[0]>chest_pos[0] and matrix[people_pos[1]][people_pos[0]-1] != water:
        people_pos[0]-=1
        walked=True

    if people_pos[0] < chest_pos[0] and matrix[people_pos[1]][people_pos[0]+1] != water:
        people_pos[0] += 1
        walked = True

    if people_pos[1]>chest_pos[1] and matrix[people_pos[1]-1][people_pos[0]] != water:
        people_pos[1]-=1
        walked = True

    if people_pos[1] < chest_pos[1] and matrix[people_pos[1]+1][people_pos[0]] != water:
        people_pos[1] += 1
        walked = True

    if not walked:

        if people_pos[0] > chest_pos[0] or (matrix[people_pos[1]][people_pos[0]-1] != water and people_pos[0] > chest_pos[0]):
            people_pos[0] -= 1

        if people_pos[0] < chest_pos[0] or (matrix[people_pos[1]][people_pos[0]+1] != water and  people_pos[0] < chest_pos[0]):
            people_pos[0] += 1
        if people_pos[1] > chest_pos[1] or (matrix[people_pos[1]-1][people_pos[0]] != water and people_pos[1] > chest_pos[1]):
            people_pos[1] -= 1
        if people_pos[1] < chest_pos[1] or (matrix[people_pos[1]+1][people_pos[0]] != water and people_pos[1] < chest_pos[1]):
            people_pos[1] += 1
        score -= 2
        trail.append([people_pos.copy(),"2"])
        #set_pix(people_pos, "2")
    else:
        score-=1
        trail.append([people_pos.copy(), "1"])
        #set_pix(people_pos, "1")

#people_pos=spawn_pos.copy()

for point in trail:
    print(point[0],point[1])
    set_pix(point[0],point[1])
print(score)
score=0

draw()
