# Python 3.11.0
import pygame

WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 1050
STEP = 20
MAX = 50
MAX_WAY_LENGTH = 999

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
MAGENTA = (255, 0, 255)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Алгоритм движения по пересеченной местности (Wave algorithm over rough terrain, Python 3.11.0)")
icon = pygame.image.load("icon.ico").convert_alpha()
terrain = pygame.image.load("Terrain.png").convert_alpha()
font1 = pygame.font.SysFont('Tahoma', 16)
font2 = pygame.font.SysFont('Tahoma', 11)
pygame.display.set_icon(icon)

Text1_r = "Кликните левой кнопкой мыши, чтобы поставить точку назначения"
Text2_r = "Построенный путь отмечен малиновым цветом"
Text31_r = "Нажмите Ctrl, чтобы показать построенный путь"
Text32_r = "Нажмите Ctrl, чтобы убрать построенный путь"
Text41_r = "Нажмите Shift, чтобы включить учет проходимости ячеек"
Text42_r = "Нажмите Shift, чтобы выключить учет проходимости ячеек"
Text51_r = "Нажмите Enter, чтобы показать проходимость и числовую волну"
Text52_r = "Нажмите Enter, чтобы убрать проходимость и числовую волну"
Text6_r = "Нажмите Space, чтобы включить / выключить паузу"
Text7_r = "Нажмите Escape, чтобы выйти из программы"
Landscape00_r = "Проходимость ячеек:"
Landscape10_r = "Светло-зеленый"
Landscape20_r = "Темно-зеленый"
Landscape30_r = "Буро-зеленый"
Landscape40_r = "Светло-коричневый"
Landscape50_r = "Темно-коричневый"
Landscape60_r = "Черный"
Landscape11_r = "-> равнина"
Landscape21_r = "-> лес"
Landscape31_r = "-> болото"
Landscape41_r = "-> плоскогорье"
Landscape51_r = "-> высокогорье"
Landscape61_r = "-> горные пики"
Landscape12_r = "-> проходимость 1"
Landscape22_r = "-> проходимость 2"
Landscape32_r = "-> проходимость 3"
Landscape42_r = "-> проходимость 4"
Landscape52_r = "-> проходимость 5"
Landscape62_r = "-> проходимости нет"

Text1_e = "Click left mouse button to set destination point"
Text2_e = "Calculated way is colored in magenta"
Text31_e = "Press Ctrl to show calculated way"
Text32_e = "Press Ctrl to hide calculated way"
Text41_e = "Press Shift to enable cell passability algorithm"
Text42_e = "Press Shift to disable cell passability algorithm"
Text51_e = "Press Enter to show cell passability and number wave"
Text52_e = "Press Enter to hide cell passability and number wave"
Text6_e = "Press Space to enable / disable pause"
Text7_e = "Press Escape to exit program"
Landscape00_e = "Cell passability:"
Landscape10_e = "Light green"
Landscape20_e = "Dark green"
Landscape30_e = "Brown green"
Landscape40_e = "Light brown"
Landscape50_e = "Dark brown"
Landscape60_e = "Black"
Landscape11_e = "-> plain"
Landscape21_e = "-> forest"
Landscape31_e = "-> swamp"
Landscape41_e = "-> plateau"
Landscape51_e = "-> highland"
Landscape61_e = "-> mountain top"
Landscape12_e = "-> passability 1"
Landscape22_e = "-> passability 2"
Landscape32_e = "-> passability 3"
Landscape42_e = "-> passability 4"
Landscape52_e = "-> passability 5"
Landscape62_e = "-> no passability"

start_game = 0
First_start = 0
CurrentX = 3
CurrentY = 3
FinishX = 3
FinishY = 3
PtX = 3
PtY = 3
show_numbers = 0
clear_field = 0
check_terrain = 0
pause = 0
show_way = 1
surface = 0

WAY = [[0 for j in range(2)] for i in range(MAX_WAY_LENGTH)]
MAP = [[0 for j in range(MAX)] for i in range(MAX)]
FIELD = [[0 for j in range(MAX)] for i in range(MAX)]
        
def FIND_WAY(AA):
    i = 0
    j = 0
    count = 1
    changes = 0
    minimum = 0
    mminimum = 0
    finish = 0
    
    neighbours = [0 for j in range(8)]
    neighbours1 = [0 for j in range(8)]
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
        for i in range (0, 8):
            neighbours1[i] = 0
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

	# добавка для случаев учета проходимости
        if AA == 1:
            if j > 0:
                neighbours1[0] = MAP[i][j - 1]
            if i < MAX - 1 and j > 0:
                neighbours1[1] = MAP[i + 1][j - 1]
            if i < MAX - 1:
                neighbours1[2] = MAP[i + 1][j]
            if i < MAX - 1 and j < MAX - 1:
                neighbours1[3] = MAP[i + 1][j + 1]
            if j < MAX - 1:
                neighbours1[4] = MAP[i][j + 1]
            if i > 0 and j < MAX - 1:
                neighbours1[5] = MAP[i - 1][j + 1]
            if i > 0:
                neighbours1[6] = MAP[i - 1][j]
            if i > 0 and j > 0:
                neighbours1[7] = MAP[i - 1][j - 1]

	# ищем минимум

	# вначале без учета проходимости ячеек
        if AA == 0:
            finish = 0
            for i in range (0, 8):
                if neighbours[i] < minimum and neighbours[i] != 0:
                    minimum = neighbours[i]	

            if CurrentX == WAY[count][0] and CurrentY < WAY[count][1] and neighbours[0] == min and finish == 0:
                i = 0
                finish = 1
            if CurrentX > WAY[count][0] and CurrentY < WAY[count][1] and neighbours[1] == min and finish == 0:
                i = 1
                finish = 1
            if CurrentX > WAY[count][0] and CurrentY == WAY[count][1] and neighbours[2] == min and finish == 0:
                i = 2
                finish = 1
            if CurrentX > WAY[count][0] and CurrentY > WAY[count][1] and neighbours[3] == min and finish == 0:
                i = 3
                finish = 1
            if CurrentX == WAY[count][0] and CurrentY > WAY[count][1] and neighbours[4] == min and finish == 0:
                i = 4
                finish = 1
            if CurrentX < WAY[count][0] and CurrentY > WAY[count][1] and neighbours[5] == min and finish == 0:
                i = 5
                finish = 1
            if CurrentX < WAY[count][0] and CurrentY == WAY[count][1] and neighbours[6] == min and finish == 0:
                i = 6
                finish = 1
            if CurrentX < WAY[count][0] and CurrentY < WAY[count][1] and neighbours[7] == min and finish == 0:
                i = 7
                finish = 1

            if finish == 0:
                for i in range (0, 8):
                    if neighbours[i] == minimum:
                        break

	# а теперь с учетом проходимости
        if AA == 1:
            mminimum = 1999
            finish = 0
            for i in range (0, 8):
                if neighbours[i] < minimum and neighbours[i] != 0:
                    minimum = neighbours[i]
            for i in range (0, 8):
                if neighbours[i] == minimum and neighbours1[i] < mminimum and neighbours1[i] != 0:
                    mminimum = neighbours1[i]

            if CurrentX == WAY[count][0] and CurrentY < WAY[count][1] and neighbours[0] == minimum and neighbours1[0] == mminimum and finish == 0:
                i = 0
                finish = 1
            if CurrentX > WAY[count][0] and CurrentY < WAY[count][1] and neighbours[1] == minimum  and neighbours1[1] == mminimum and finish == 0:
                i = 1
                finish = 1
            if CurrentX > WAY[count][0] and CurrentY == WAY[count][1] and neighbours[2] == minimum  and neighbours1[2] == mminimum and finish == 0:
                i = 2
                finish = 1
            if CurrentX > WAY[count][0] and CurrentY > WAY[count][1] and neighbours[3] == minimum  and neighbours1[3] == mminimum and finish == 0:
                i = 3
                finish = 1
            if CurrentX == WAY[count][0] and CurrentY > WAY[count][1] and neighbours[4] == minimum  and neighbours1[4] == mminimum and finish == 0:
                i = 4
                finish = 1
            if CurrentX < WAY[count][0] and CurrentY > WAY[count][1] and neighbours[5] == minimum  and neighbours1[5] == mminimum and finish == 0:
                i = 5
                finish = 1
            if CurrentX < WAY[count][0] and CurrentY == WAY[count][1] and neighbours[6] == minimum  and neighbours1[6] == mminimum and finish == 0:
                i = 6
                finish = 1
            if CurrentX < WAY[count][0] and CurrentY < WAY[count][1] and neighbours[7] == minimum  and neighbours1[7] == mminimum and finish == 0:
                i = 7
                finish = 1

            if finish == 0:
                for i in range (0, 8):
                    if neighbours[i] == minimum and neighbours1[i] == mminimum:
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
    global CurrentX, CurrentY, FinishX, FinishY
    
    window.fill(WHITE)
    window.blit(terrain, (0, 0))

    # показать маршрут движения
    if FinishX != CurrentX or FinishY != CurrentY:

        # ставим конечную точку
        pygame.draw.line(window, RED, (FinishX * STEP + 3, FinishY * STEP + 3), ((FinishX + 1) * STEP - 3, (FinishY + 1) * STEP - 3), 4)
        pygame.draw.line(window, RED, ((FinishX + 1) * STEP - 3, FinishY * STEP + 3), (FinishX * STEP + 3, (FinishY + 1) * STEP - 3), 4)

        CurrentX = WAY[0][0]
        CurrentY = WAY[0][1]

        if show_way == 1:
            for i in range (0, MAX_WAY_LENGTH - 1):
                if WAY[i + 1][0] == 0 and WAY[i + 1][1] == 0:
                    break
                pygame.draw.rect(window, MAGENTA, (WAY[i][0] * STEP + 4, WAY[i][1] * STEP + 4, STEP - 8, STEP - 8))

    # ставим начальную точку
    pygame.draw.rect(window, BLUE, (CurrentX * STEP, CurrentY * STEP, STEP + 1, STEP + 1))

    # рисуем квадратик пользовательского ввода
    pygame.draw.rect(window, MAGENTA, (PtX * STEP - 1, PtY * STEP - 1, STEP + 3, STEP + 3), 4)

    # показать проходимость и числовую волну
    hundreds = 0
    decimals = 0
    if show_numbers == 1:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] != 999:
                    if FIELD[i][j] >= 100:
                        hundreds = int(FIELD[i][j] / 100)
                        text_to_set = font2.render(str(hundreds), True, GRAY)
                        window.blit(text_to_set, (i * STEP + 1, j * STEP + 1))
                    if FIELD[i][j] >= 10:
                        decimals = int((FIELD[i][j] - hundreds * 100) / 10)
                        text_to_set = font2.render(str(decimals), True, GRAY)
                        window.blit(text_to_set, (i * STEP + 7, j * STEP + 1))
                    if FIELD[i][j] >= 0:
                        text_to_set = font2.render(str(int(FIELD[i][j] % 10)), True, GRAY)
                        window.blit(text_to_set, (i * STEP + 13, j * STEP + 1))
                text_to_set = font2.render(str(MAP[i][j]), True, (200, 0, 0))
                window.blit(text_to_set, (i * STEP + 3, j * STEP + 8))

    # пишем надписи на русском
    text_to_set = font1.render(Text1_r, True, BLACK)
    window.blit(text_to_set, (1010, 10))
    text_to_set = font1.render(Text2_r, True, BLACK)
    window.blit(text_to_set, (1010, 30))
    if show_way == 0:
        text_to_set = font1.render(Text31_r, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 50))
    if show_way == 1:
        text_to_set = font1.render(Text32_r, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 50))
    if check_terrain == 0:
        text_to_set = font1.render(Text41_r, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 70))
    if check_terrain == 1:
        text_to_set = font1.render(Text42_r, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 70))
    if show_numbers == 0:
        text_to_set = font1.render(Text51_r, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 90))
    if show_numbers == 1:
        text_to_set = font1.render(Text52_r, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 90))
    text_to_set = font1.render(Text6_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 110))
    text_to_set = font1.render(Text7_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 130))

    text_to_set = font1.render(Landscape00_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 170))

    text_to_set = font1.render(Landscape10_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 190))
    text_to_set = font1.render(Landscape20_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 210))
    text_to_set = font1.render(Landscape30_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 230))
    text_to_set = font1.render(Landscape40_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 250))
    text_to_set = font1.render(Landscape50_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 270))
    text_to_set = font1.render(Landscape60_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 290))

    text_to_set = font1.render(Landscape11_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 190))
    text_to_set = font1.render(Landscape21_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 210))
    text_to_set = font1.render(Landscape31_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 230))
    text_to_set = font1.render(Landscape41_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 250))
    text_to_set = font1.render(Landscape51_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 270))
    text_to_set = font1.render(Landscape61_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 290))

    text_to_set = font1.render(Landscape12_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 190))
    text_to_set = font1.render(Landscape22_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 210))
    text_to_set = font1.render(Landscape32_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 230))
    text_to_set = font1.render(Landscape42_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 250))
    text_to_set = font1.render(Landscape52_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 270))
    text_to_set = font1.render(Landscape62_r, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 290))

    # пишем надписи на английском
    text_to_set = font1.render(Text1_e, True, BLACK)
    window.blit(text_to_set, (1010, 330))
    text_to_set = font1.render(Text2_e, True, BLACK)
    window.blit(text_to_set, (1010, 350))
    if show_way == 0:
        text_to_set = font1.render(Text31_e, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 370))
    if show_way == 1:
        text_to_set = font1.render(Text32_e, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 370))
    if check_terrain == 0:
        text_to_set = font1.render(Text41_e, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 390))
    if check_terrain == 1:
        text_to_set = font1.render(Text42_e, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 390))
    if show_numbers == 0:
        text_to_set = font1.render(Text51_e, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 410))
    if show_numbers == 1:
        text_to_set = font1.render(Text52_e, True, BLACK)
        window.blit(text_to_set, (MAX * STEP + 10, 410))
    text_to_set = font1.render(Text6_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 430))
    text_to_set = font1.render(Text7_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 450))

    text_to_set = font1.render(Landscape00_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 490))

    text_to_set = font1.render(Landscape10_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 510))
    text_to_set = font1.render(Landscape20_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 530))
    text_to_set = font1.render(Landscape30_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 550))
    text_to_set = font1.render(Landscape40_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 570))
    text_to_set = font1.render(Landscape50_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 590))
    text_to_set = font1.render(Landscape60_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 10, 610))

    text_to_set = font1.render(Landscape11_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 510))
    text_to_set = font1.render(Landscape21_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 530))
    text_to_set = font1.render(Landscape31_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 550))
    text_to_set = font1.render(Landscape41_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 570))
    text_to_set = font1.render(Landscape51_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 590))
    text_to_set = font1.render(Landscape61_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 210, 610))

    text_to_set = font1.render(Landscape12_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 510))
    text_to_set = font1.render(Landscape22_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 530))
    text_to_set = font1.render(Landscape32_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 550))
    text_to_set = font1.render(Landscape42_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 570))
    text_to_set = font1.render(Landscape52_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 590))
    text_to_set = font1.render(Landscape62_e, True, BLACK)
    window.blit(text_to_set, (MAX * STEP + 410, 610))
    
    pygame.display.update()
    
def TIMER_TICK():
    global clear_field
    
    if FinishX != CurrentX or FinishY != CurrentY:
        if check_terrain == 0:
            FIND_WAY(0)
        if check_terrain == 1:
            FIND_WAY(1)

    # при достижении точки назначения на всякий случай очистим поле от всяких остаточных чисел
    if FinishX == CurrentX and FinishY == CurrentY and clear_field == 0:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] != 999:
                    FIELD[i][j] = 0
        clear_field = 1 # очистка поля выполнена, чтобы не делать эту процедуру всякую итерацию тамера
        
    DRAW_VIEW()
    
def main():
    global start_game, PtX, PtY, FinishX, FinishY, show_way, check_terrain, show_numbers, pause, clear_field
    i = 0
    j = 0
    finish = 0
    Red = 0
    Green = 0
    Blue = 0
    color = 0
    
    run = True
    
    if start_game == 0:
        window.fill(WHITE)
        window.blit(terrain, (0, 0))
        
        for i in range (0, MAX):
            for j in range (0, MAX):
                color = window.get_at((i * 20 + 1, j * 20 + 1))
                Red = color.r
                Green = color.g
                Blue = color.b
                if Red == 100 and Green == 255 and Blue == 0:
                    MAP[i][j] = 1   # равнина
                if Red == 0 and Green == 100 and Blue == 0:
                    MAP[i][j] = 2   # лес
                if Red == 50 and Green == 50 and Blue == 0:
                    MAP[i][j] = 3   # болото
                if Red == 150 and Green == 100 and Blue == 70:
                    MAP[i][j] = 4   # плоскогорье
                if Red == 100 and Green == 70 and Blue == 30:
                    MAP[i][j] = 5   # высокогорье
                if Red == 0 and Green == 0 and Blue == 0:
                    MAP[i][j] = 999 # горные пики
                    FIELD[i][j] = 999
                    
        for i in range (0, MAX):
            for j in range (0, MAX):
                if MAP[i][j] == 0:
                    MAP[i][j] = 1
        
        clock = pygame.time.Clock()
        
        start_game = 1

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:                    
                if event.key == pygame.K_ESCAPE:
                    run = False
                if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                    finish = 0
                    if show_way == 0:
                        show_way = 1
                        finish = 1
                    if show_way == 1 and finish == 0:
                        show_way = 0
                if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                    finish = 0
                    if check_terrain == 0:
                        check_terrain = 1
                        finish = 1
                    if check_terrain == 1 and finish == 0:
                        check_terrain = 0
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
            elif event.type == pygame.MOUSEMOTION:
                PtX = int(event.pos[0] / STEP)
                PtY = int(event.pos[1] / STEP)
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

        if pause == 0:           
            clock.tick(20)
            TIMER_TICK()
        
    pygame.quit()

if __name__ == "__main__":
    main()
