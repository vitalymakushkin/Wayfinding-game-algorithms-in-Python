# Python 3.11.0
import pygame

WINDOW_WIDTH = 1900
WINDOW_HEIGHT = 1250
STEP = 60
MAX = 20
MAX_WAY_LENGTH = 999

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
RED = (255, 0, 0)
MAGENTA = (255, 0, 255)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Использование волнового алгоритма в игре (Using wave algorithm in game, Python 3.11.0)")
icon = pygame.image.load("icon.ico").convert_alpha()
warrior = pygame.image.load("warrior.png").convert_alpha()
tree = pygame.image.load("tree.png").convert_alpha()
tree.set_colorkey((255, 255, 255))
tree_top = pygame.image.load("tree_top.png").convert_alpha()
tree_top.set_colorkey((255, 255, 255))
grass = pygame.image.load("grass.png").convert_alpha()
cursor = pygame.image.load("cursor.png").convert_alpha()
font1 = pygame.font.SysFont('Tahoma', 20)
pygame.display.set_icon(icon)

Text1_r = "FPS (кадры в секунду):"
Text2_1_r = "Способ построения пути: ортогональный"
Text2_2_r = "Способ построения пути: диагональный"
Text2_3_r = "Способ построения пути: комбинированный"
Text3_r = "Кликните левой кнопкой мыши, чтобы поставить точку назначения"
Text4_r = "Кликните правой кнопкой мыши, чтобы поставить или убрать деревья"
Text5_r = "Нажмите Shift, чтобы показать / убрать построенный путь"
Text6_r = "Нажмите Ctrl, чтобы изменить способ построения пути"
Text7_r = "Нажмите Enter, чтобы показать / убрать числовую волну"
Text8_r = "Нажмите Space, чтобы включить / выключить паузу"
Text9_r = "Нажмите кнопки 'вверх' / 'вниз', чтобы ускорить / замедлить движение"
Text10_r = "Нажмите Escape, чтобы выйти из программы"

Text1_e = "FPS (frames per second):"
Text2_1_e = "Way plotting: ortogonal"
Text2_2_e = "Way plotting: diagonal"
Text2_3_e = "Way plotting: combined"
Text3_e = "Click left mouse button to set destination point"
Text4_e = "Click right mouse button to set or remove trees"
Text5_e = "Press Shift to show / hide plotted way"
Text6_e = "Press Ctrl to change way plotting"
Text7_e = "Press Enter to show / hide number wave"
Text8_e = "Press Space to enable / disable pause"
Text9_e = "Press buttons 'up' / 'down' to increase / decrease FPS"
Text10_e = "Press Escape to exit program"

start_game = 0
CursorX = 0
CursorY = 0
XX = 0
YY = 0
intermediate = 10
CurrentX = 3
CurrentY = 3
FinishX = 3
FinishY = 3
PtX = 3
PtY = 3
way_plotting = 0
show_way = 0
show_numbers = 0
clear_field = 0
pause = 0
FPS = 20

WAY = [[0 for j in range(2)] for i in range(MAX_WAY_LENGTH)]

UNIT = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

FIELD = [
	[ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 ]
]
        
def FIND_WAY_ORTOGONAL():
    i = 0
    j = 0
    count = 1
    changes = 0
    minimum = 0
    finish = 0
    
    neighbours = [0 for j in range(4)]
    WAY_TEMP = [[0 for j in range(2)] for i in range(MAX_WAY_LENGTH)]

    # заполняем поле числовой волной
    # 1 - начало, 999 - блок
    for i in range (0, MAX):
        for j in range (0, MAX):
                  if FIELD[i][j] != 999:
                      FIELD[i][j] = 0
    FIELD[CurrentX][CurrentY] = 1

    while True:
        changes = 0
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] == count:
                    if i > 0 and FIELD[i - 1][j] == 0:
                        FIELD[i - 1][j] = count + 1
                        changes = 1
                    if i < MAX - 1 and FIELD[i + 1][j] == 0:
                        FIELD[i + 1][j] = count + 1
                        changes = 1
                    if j > 0 and FIELD[i][j - 1] == 0:
                        FIELD[i][j - 1] = count + 1
                        changes = 1
                    if j < MAX - 1 and FIELD[i][j + 1] == 0:
                        FIELD[i][j + 1] = count + 1
                        changes = 1
                    if i > 0 and i == FinishX - 1 and j == FinishY:
                        finish = 1
                    if i < MAX - 1 and i == FinishX + 1 and j == FinishY:
                        finish = 1
                    if j > 0 and i == FinishX and j == FinishY - 1:
                        finish = 1
                    if j < MAX - 1 and i == FinishX and j == FinishY + 1:
                        finish = 1
                if finish == 1:
                    break
            if finish == 1:
                break
        count += 1
        if changes == 0 or finish == 1:
            break

    # ищем путь
    for i in range (0, MAX_WAY_LENGTH):
        WAY[i][0] = 0
        WAY[i][1] = 0
        WAY_TEMP[i][0] = 0
        WAY_TEMP[i][1] = 0
	
    WAY[0][0] = FinishX
    WAY[0][1] = FinishY

    for count in range (0, MAX_WAY_LENGTH):
        minimum = 999
        for i in range (0, 4):
            neighbours[i] = 0
        i = WAY[count][0]
        j = WAY[count][1]

	# если соседняя клетка - точка старта, то прерываем цикл
        if j > 0:
            if FIELD[i][j - 1] == 1:
                break
        if j < MAX - 1:
            if FIELD[i][j + 1] == 1:
                break
        if i > 0:
            if FIELD[i - 1][j] == 1:
                break
        if i < MAX - 1:
            if FIELD[i + 1][j] == 1:
                break

	# заполняем массив 'neighbours' соседними числами по часовой стрелке
        if j > 0 and FIELD[i][j - 1] != 999:
            neighbours[0] = FIELD[i][j - 1]
        if i < MAX - 1 and FIELD[i + 1][j] != 999:
            neighbours[1] = FIELD[i + 1][j]
        if j < MAX - 1 and FIELD[i][j + 1] != 999:
            neighbours[2] = FIELD[i][j + 1]
        if i > 0 and FIELD[i - 1][j] != 999:
            neighbours[3] = FIELD[i - 1][j]

	# ищем минимум
        for i in range (0, 4):
            if neighbours[i] < minimum and neighbours[i] != 0:
                minimum = neighbours[i]
        for i in range (0, 4):
            if neighbours[i] == minimum:
                break

	# дополняем маршрут новой точкой движения
        if i == 0:
            WAY[count + 1][0] = WAY[count][0]
        if i == 0:
            WAY[count + 1][1] = WAY[count][1] - 1
        if i == 1:
            WAY[count + 1][0] = WAY[count][0] + 1
        if i == 1:
            WAY[count + 1][1] = WAY[count][1]
        if i == 2:
            WAY[count + 1][0] = WAY[count][0]
        if i == 2:
            WAY[count + 1][1] = WAY[count][1] + 1
        if i == 3:
            WAY[count + 1][0] = WAY[count][0] - 1
        if i == 3:
            WAY[count + 1][1] = WAY[count][1]

    # переворачиваем массив WAY задом наперед
    for i in range (0, count + 1):
        WAY_TEMP[i][0] = WAY[count - i][0]
        WAY_TEMP[i][1] = WAY[count - i][1]
    for i in range (0, count + 1):
        WAY[i][0] = WAY_TEMP[i][0]
        WAY[i][1] = WAY_TEMP[i][1]

def FIND_WAY_DIAGONAL():
    i = 0
    j = 0
    count = 1
    changes = 0
    minimum = 0
    finish = 0
    
    neighbours = [0 for j in range(8)]
    WAY_TEMP = [[0 for j in range(2)] for i in range(MAX_WAY_LENGTH)]

    # заполняем поле числовой волной
    # 1 - начало, 999 - блок
    for i in range (0, MAX):
        for j in range (0, MAX):
            if FIELD[i][j] != 999:
                  FIELD[i][j] = 0
    FIELD[CurrentX][CurrentY] = 1

    while True:
        changes = 0
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] == count:
                    if i > 0 and j > 0 and FIELD[i - 1][j - 1] == 0:
                        FIELD[i - 1][j - 1] = count + 1
                        changes = 1
                    if i > 0 and FIELD[i - 1][j] == 0:
                        FIELD[i - 1][j] = count + 1
                        changes = 1
                    if i > 0 and j < MAX - 1 and FIELD[i - 1][j + 1] == 0:
                        FIELD[i - 1][j + 1] = count + 1
                        changes = 1
                    if i < MAX - 1 and j < MAX - 1 and FIELD[i + 1][j + 1] == 0:
                        FIELD[i + 1][j + 1] = count + 1
                        changes = 1
                    if i < MAX - 1 and FIELD[i + 1][j] == 0:
                        FIELD[i + 1][j] = count + 1
                        changes = 1
                    if i < MAX - 1 and j > 0 and FIELD[i + 1][j - 1] == 0:
                        FIELD[i + 1][j - 1] = count + 1
                        changes = 1
                    if j > 0 and FIELD[i][j - 1] == 0:
                        FIELD[i][j - 1] = count + 1
                        changes = 1
                    if j < MAX - 1 and FIELD[i][j + 1] == 0:
                        FIELD[i][j + 1] = count + 1
                        changes = 1
                    if i > 0 and j > 0 and i == FinishX - 1 and j == FinishY - 1:
                        finish = 1
                    if j > 0 and i == FinishX and j == FinishY - 1:
                        finish = 1
                    if i < MAX - 1 and j > 0 and i == FinishX + 1 and j == FinishY - 1:
                        finish = 1
                    if i < MAX - 1 and i == FinishX + 1 and j == FinishY:
                        finish = 1
                    if i > 0 and j > 0 and i == FinishX + 1 and j == FinishY + 1:
                        finish = 1
                    if j < MAX - 1 and i == FinishX and j == FinishY + 1:
                        finish = 1
                    if i > 0 and j < MAX - 1 and i == FinishX - 1 and j == FinishY + 1:
                        finish = 1
                    if i > 0 and i == FinishX - 1 and j == FinishY:
                        finish = 1
                if finish == 1:
                    break
            if finish == 1:
                break
        count += 1
        if changes == 0 or finish == 1:
            break 

    # ищем путь
    for i in range (0, MAX_WAY_LENGTH):
        WAY[i][0] = 0
        WAY[i][1] = 0
        WAY_TEMP[i][0] = 0
        WAY_TEMP[i][1] = 0
	
    WAY[0][0] = FinishX
    WAY[0][1] = FinishY

    for count in range (0, MAX_WAY_LENGTH):
        minimum = 999
        for i in range (0, 8):
            neighbours[i] = 0
        i = WAY[count][0]
        j = WAY[count][1]

	# если соседняя клетка - точка старта, то прерываем цикл		
        if j > 0:
            if FIELD[i][j - 1] == 1:
                break
        if i < MAX - 1 and j > 0:
            if FIELD[i + 1][j - 1] == 1:
                break
        if i < MAX - 1:
            if FIELD[i + 1][j] == 1:
                break
        if i < MAX - 1 and j < MAX - 1:
            if FIELD[i + 1][j + 1] == 1:
                break
        if j < MAX - 1:
            if FIELD[i][j + 1] == 1:
                break
        if i > 0 and j < MAX - 1:
            if FIELD[i - 1][j + 1] == 1:
                break
        if i > 0:
            if FIELD[i - 1][j] == 1:
                break
        if i > 0 and j > 0:
            if FIELD[i - 1][j - 1] == 1:
                break

	# заполняем массив 'neighbours' соседними числами по часовой стрелке
        if j > 0 and FIELD[i][j - 1] != 999:
            neighbours[0] = FIELD[i][j - 1]
        if i < MAX - 1 and j > 0 and FIELD[i + 1][j - 1] != 999:
            neighbours[1] = FIELD[i + 1][j - 1]
        if i < MAX - 1 and FIELD[i + 1][j] != 999:
            neighbours[2] = FIELD[i + 1][j]
        if i < MAX - 1 and j < MAX - 1 and FIELD[i + 1][j + 1] != 999:
            neighbours[3] = FIELD[i + 1][j + 1]
        if j < MAX - 1 and FIELD[i][j + 1] != 999:
            neighbours[4] = FIELD[i][j + 1]
        if i > 0 and j < MAX - 1 and FIELD[i - 1][j + 1] != 999:
            neighbours[5] = FIELD[i - 1][j + 1]
        if i > 0 and FIELD[i - 1][j] != 999:
            neighbours[6] = FIELD[i - 1][j]
        if i > 0 and j > 0 and FIELD[i - 1][j - 1] != 999:
            neighbours[7] = FIELD[i - 1][j - 1]

	# ищем минимум
        for i in range (0, 8):
            if neighbours[i] < minimum and neighbours[i] != 0:
                minimum = neighbours[i]
        for i in range (0, 8):
            if neighbours[i] == minimum:
                break

	# дополняем маршрут новой точкой движения
        if i == 0:
            WAY[count + 1][0] = WAY[count][0]
        if i == 0:
            WAY[count + 1][1] = WAY[count][1] - 1
        if i == 1:
            WAY[count + 1][0] = WAY[count][0] + 1
        if i == 1:
            WAY[count + 1][1] = WAY[count][1] - 1
        if i == 2:
            WAY[count + 1][0] = WAY[count][0] + 1
        if i == 2:
            WAY[count + 1][1] = WAY[count][1]
        if i == 3:
            WAY[count + 1][0] = WAY[count][0] + 1
        if i == 3:
            WAY[count + 1][1] = WAY[count][1] + 1
        if i == 4:
            WAY[count + 1][0] = WAY[count][0]
        if i == 4:
            WAY[count + 1][1] = WAY[count][1] + 1
        if i == 5:
            WAY[count + 1][0] = WAY[count][0] - 1
        if i == 5:
            WAY[count + 1][1] = WAY[count][1] + 1
        if i == 6:
            WAY[count + 1][0] = WAY[count][0] - 1
        if i == 6:
            WAY[count + 1][1] = WAY[count][1]
        if i == 7:
            WAY[count + 1][0] = WAY[count][0] - 1
        if i == 7:
            WAY[count + 1][1] = WAY[count][1] - 1

    # переворачиваем массив WAY задом наперед
    for i in range (0, count + 1):
        WAY_TEMP[i][0] = WAY[count - i][0]
        WAY_TEMP[i][1] = WAY[count - i][1]
    for i in range (0, count + 1):
        WAY[i][0] = WAY_TEMP[i][0]
        WAY[i][1] = WAY_TEMP[i][1]

def DRAW_VIEW():
    global CurrentX, CurrentY, intermediate, XX, YY
    
    window.fill(WHITE)

    # рисуем траву
    for i in range (0, MAX):
        for j in range (0, MAX):
            if FIELD[i][j] != 999:
                window.blit(grass, (i * STEP, j * STEP))

    # разлиновываем поле
    if show_numbers == 1:
        for i in range (0, MAX + 1):
            pygame.draw.line(window, GRAY, (i * STEP, 0), (i * STEP, MAX * STEP))
            pygame.draw.line(window, GRAY, (0, i * STEP), (MAX * STEP, i * STEP))

    # показать маршрут движения
    if FinishX != CurrentX or FinishY != CurrentY:

	# ставим конечную точку
        pygame.draw.line(window, RED, (FinishX * STEP + 10, FinishY * STEP + 10), ((FinishX + 1) * STEP - 10, (FinishY + 1) * STEP - 10), 10)
        pygame.draw.line(window, RED, ((FinishX + 1) * STEP - 10, FinishY * STEP + 10), (FinishX * STEP + 10, (FinishY + 1) * STEP - 10), 10)

        if CurrentX == WAY[0][0] and CurrentY > WAY[0][1]:
            intermediate = 18
        if CurrentX < WAY[0][0] and CurrentY > WAY[0][1]:
            intermediate = 28
        if CurrentX < WAY[0][0] and CurrentY == WAY[0][1]:
            intermediate = 38
        if CurrentX < WAY[0][0] and CurrentY < WAY[0][1]:
            intermediate = 48
        if CurrentX == WAY[0][0] and CurrentY < WAY[0][1]:
            intermediate = 58
        if CurrentX > WAY[0][0] and CurrentY < WAY[0][1]:
            intermediate = 68
        if CurrentX > WAY[0][0] and CurrentY == WAY[0][1]:
            intermediate = 78
        if CurrentX > WAY[0][0] and CurrentY > WAY[0][1]:
            intermediate = 88

        CurrentX = WAY[0][0]
        CurrentY = WAY[0][1]

	# отображаем маршрут движения
        if show_way == 1:
            for i in range (0, MAX_WAY_LENGTH - 1):
                if WAY[i + 1][0] == 0 and WAY[i + 1][1] == 0:
                    break
                pygame.draw.rect(window, MAGENTA, (WAY[i][0] * STEP + 10, WAY[i][1] * STEP + 10, STEP - 20, STEP - 20))

    # показать числовую волну	
    hundreds = 0
    decimals = 0
    if show_numbers == 1:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] != 999:
                    if FIELD[i][j] >= 100:
                        hundreds = int(FIELD[i][j] / 100)
                        text_to_set = font1.render(str(hundreds), True, GRAY)
                        window.blit(text_to_set, (i * STEP + 6, j * STEP + 15))
                    if FIELD[i][j] >= 10:
                        decimals = int((FIELD[i][j] - hundreds * 100) / 10)
                        text_to_set = font1.render(str(decimals), True, GRAY)
                        window.blit(text_to_set, (i * STEP + 15, j * STEP + 15))
                    if FIELD[i][j] >= 0:
                        text_to_set = font1.render(str(int(FIELD[i][j] % 10)), True, GRAY)
                        window.blit(text_to_set, (i * STEP + 24, j * STEP + 15))
                        
    # рисуем деревья
    for i in range (0, MAX):
        for j in range (0, MAX):
            if FIELD[i][j] == 999:
                window.blit(tree, (i * STEP, j * STEP - 30))

    # рисуем изображение рыцаря
    XX = int(intermediate / 10) - 1
    YY = intermediate % 10
    YYY = int(YY / 2)
    if intermediate >= 10 and intermediate < 20:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2, (CurrentY - 1) * STEP + STEP - (8 - YY) * (STEP / 8)))
    if intermediate >= 20 and intermediate < 30:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2 - STEP + (8 - YY) * (STEP / 8), (CurrentY - 1) * STEP + STEP - (8 - YY) * (STEP / 8)))        
    if intermediate >= 30 and intermediate < 40:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2 - STEP + (8 - YY) * (STEP / 8), (CurrentY - 1) * STEP))        
    if intermediate >= 40 and intermediate < 50:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2 - STEP + (8 - YY) * (STEP / 8), (CurrentY - 1) * STEP - STEP + (8 - YY) * (STEP / 8)))        
    if intermediate >= 50 and intermediate < 60:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2, (CurrentY - 1) * STEP - STEP + (8 - YY) * (STEP / 8)))        
    if intermediate >= 60 and intermediate < 70:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2 + STEP - (8 - YY) * (STEP / 8), (CurrentY - 1) * STEP - STEP + (8 - YY) * (STEP / 8)))        
    if intermediate >= 70 and intermediate < 80:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2 + STEP - (8 - YY) * (STEP / 8), (CurrentY - 1) * STEP))        
    if intermediate >= 80 and intermediate < 90:
        window.blit(UNIT[YYY][XX], ((CurrentX - 1) * STEP + STEP / 2 + STEP - (8 - YY) * (STEP / 8), (CurrentY - 1) * STEP + STEP - (8 - YY) * (STEP / 8)))

    # когда рыцарь оказывается сверху текстуры дерева, его спрайт наезжает на нее, поэтому перерисуем верхушку дерева
    if CurrentY < MAX - 2 and FIELD[CurrentX][CurrentY + 1] == 999:
        window.blit(tree_top, (CurrentX * STEP, CurrentY * STEP + 30))
        
    # рисуем квадратик пользовательского ввода
    pygame.draw.rect(window, MAGENTA, (PtX * STEP - 1, PtY * STEP - 1, STEP + 3, STEP + 3), 4)

    # русские надписи
    text_to_set = font1.render(Text1_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 10))
    text_to_set = font1.render(str(FPS), True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 240, 10))
    if way_plotting == 0:
        text_to_set = font1.render(Text2_1_r, True, BLACK)
    if way_plotting == 1:
        text_to_set = font1.render(Text2_2_r, True, BLACK)
    if way_plotting == 2:
        text_to_set = font1.render(Text2_3_r, True, BLACK)    
    window.blit(text_to_set, (MAX * STEP + 10, 35))
        
    text_to_set = font1.render(Text3_r, True, BLACK)    
    window.blit(text_to_set, (MAX * STEP + 10, 60))
    text_to_set = font1.render(Text4_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 85))
    text_to_set = font1.render(Text5_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 110))
    text_to_set = font1.render(Text6_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 135))
    text_to_set = font1.render(Text7_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 160))
    text_to_set = font1.render(Text8_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 185))
    text_to_set = font1.render(Text9_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 210))
    text_to_set = font1.render(Text10_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 235))

    # английские надписи
    text_to_set = font1.render(Text1_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 310))
    text_to_set = font1.render(str(FPS), True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 240, 310))
    if way_plotting == 0:
        text_to_set = font1.render(Text2_1_e, True, BLACK)
    if way_plotting == 1:
        text_to_set = font1.render(Text2_2_e, True, BLACK)
    if way_plotting == 2:
        text_to_set = font1.render(Text2_3_e, True, BLACK)    
    window.blit(text_to_set, (MAX * STEP + 10, 335))
        
    text_to_set = font1.render(Text3_e, True, BLACK)    
    window.blit(text_to_set, (MAX * STEP + 10, 360))
    text_to_set = font1.render(Text4_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 385))
    text_to_set = font1.render(Text5_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 410))
    text_to_set = font1.render(Text6_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 435))
    text_to_set = font1.render(Text7_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 460))
    text_to_set = font1.render(Text8_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 485))
    text_to_set = font1.render(Text9_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 510))
    text_to_set = font1.render(Text10_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 535))

    # нарисуем курсор
    window.blit(cursor, (CursorX - 5, CursorY - 10))
    
    pygame.display.update()
    
def TIMER_TICK():
    global intermediate, clear_field
    
    if intermediate % 10 != 0:
        intermediate -= 1
    if intermediate % 10 == 0:
        if FinishX != CurrentX or FinishY != CurrentY:
            if way_plotting == 0:
                FIND_WAY_ORTOGONAL()
            if way_plotting == 1:
                FIND_WAY_DIAGONAL()
            if way_plotting == 2:   
                finish = 0
                if FinishX > CurrentX and FinishY < CurrentY and FIELD[CurrentX + 1][CurrentY] != 999 and FIELD[CurrentX + 1][CurrentY - 1] != 999 and FIELD[CurrentX][CurrentY - 1] != 999 and finish == 0:
                    FIND_WAY_DIAGONAL()
                    finish = 1
                if FinishX > CurrentX and FinishY > CurrentY and FIELD[CurrentX + 1][CurrentY] != 999 and FIELD[CurrentX + 1][CurrentY + 1] != 999 and FIELD[CurrentX][CurrentY + 1] != 999 and finish == 0:
                    FIND_WAY_DIAGONAL()
                    finish = 1
                if FinishX < CurrentX and FinishY > CurrentY and FIELD[CurrentX - 1][CurrentY] != 999 and FIELD[CurrentX - 1][CurrentY + 1] != 999 and FIELD[CurrentX][CurrentY + 1] != 999 and finish == 0:
                    FIND_WAY_DIAGONAL()
                    finish = 1
                if FinishX < CurrentX and FinishY < CurrentY and FIELD[CurrentX - 1][CurrentY] != 999 and FIELD[CurrentX - 1][CurrentY - 1] != 999 and FIELD[CurrentX][CurrentY - 1] != 999 and finish == 0:
                    FIND_WAY_DIAGONAL()
                    finish = 1
                if finish == 0:
                    FIND_WAY_ORTOGONAL()
                
	# при достижении точки назначения на всякий случай очистим поле от всяких остаточных чисел
        if FinishX == CurrentX and FinishY == CurrentY and clear_field == 0:
            for i in range (0, MAX):
                for j in range (0, MAX):
                    if FIELD[i][j] != 999:
                        FIELD[i][j] = 0
            clear_field = 1 # очистка поля выполнена, чтобы не делать эту процедуру всякую итерацию тамера
        
    DRAW_VIEW()
    
def main():
    global start_game, CursorX, CursorY, PtX, PtY, FinishX, FinishY, show_way, show_numbers, way_plotting, pause, clear_field, FPS
    i = 0
    j = 0
    finish = 0
    
    run = True
    
    if start_game == 0:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] == 1:
                    FIELD[i][j] = 999

        # разрежем и отмасштабируем картинку рыцаря
        for i in range (0, 5):
            for j in range (0, 5):
                new_surf1 = pygame.transform.chop(warrior, pygame.Rect((0, 0, j * 250, 0)))
                new_surf2 = pygame.transform.chop(new_surf1, pygame.Rect((0, 0, 0, i * 250)))
                new_surf3 = pygame.transform.chop(new_surf2, pygame.Rect((250, 0, new_surf2.get_width(), 0)))
                new_surf4 = pygame.transform.chop(new_surf3, pygame.Rect((0, 250, 0, new_surf3.get_height())))
                scaled_image = pygame.transform.scale(new_surf4, (130, 130))
                UNIT[i][j] = scaled_image
                
        for i in range (0, 5):
            for j in range (0, 3):
                new_surf1 = pygame.transform.chop(warrior, pygame.Rect((0, 0, (3 - j) * 250, 0)))
                new_surf2 = pygame.transform.chop(new_surf1, pygame.Rect((0, 0, 0, i * 250)))
                new_surf3 = pygame.transform.chop(new_surf2, pygame.Rect((250, 0, new_surf2.get_width(), 0)))
                new_surf4 = pygame.transform.chop(new_surf3, pygame.Rect((0, 250, 0, new_surf3.get_height())))
                new_surf5 = pygame.transform.flip(new_surf4, True, False)
                scaled_image = pygame.transform.scale(new_surf5, (130, 130))
                UNIT[i][5 + j] = scaled_image
                
        pygame.mouse.set_visible(False)    
        clock = pygame.time.Clock()        
        start_game = 1

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:                    
                if event.key == pygame.K_ESCAPE:
                    run = False
                if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                    finish = 0
                    if show_way == 0:
                        show_way = 1
                        finish = 1
                    if show_way == 1 and finish == 0:
                        show_way = 0
                if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                    if way_plotting < 3:
                        way_plotting += 1
                    if way_plotting == 3:
                        way_plotting = 0
                if event.key == pygame.K_RETURN:
                    finish = 0
                    if show_numbers == 0:
                        show_numbers = 1
                        finish = 1
                    if show_numbers == 1 and finish == 0:
                        show_numbers = 0
                if event.key == pygame.K_SPACE:
                    finish = 0
                    if pause == 0:
                        pause = 1
                        finish = 1
                    if pause == 1 and finish == 0:
                        pause = 0
                if event.key == pygame.K_DOWN:
                    if FPS > 10:
                        FPS -= 1
                if event.key == pygame.K_UP:
                    if FPS < 50:
                        FPS += 1			
            elif event.type == pygame.MOUSEMOTION:
                CursorX = event.pos[0]
                CursorY = event.pos[1]
                PtX = int(CursorX / STEP)
                PtY = int(CursorY / STEP)
                if PtX > MAX - 1:
                    PtX = MAX - 1
                if PtY > MAX - 1:
                    PtY = MAX - 1
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if FIELD[PtX][PtY] != 999:
                        FinishX = PtX
                        FinishY = PtY
                        clear_field = 0
                if event.button == 3:
                    finish = 0
                    if FIELD[PtX][PtY] == 0:
                        if PtX != CurrentX or PtY != CurrentY:
                            FIELD[PtX][PtY] = 999
                            finish = 1
                    if FIELD[PtX][PtY] == 999 and finish == 0:
                        FIELD[PtX][PtY] = 0

        if pause == 0:           
            clock.tick(FPS)
            TIMER_TICK()
        
    pygame.quit()

if __name__ == "__main__":
    main()
