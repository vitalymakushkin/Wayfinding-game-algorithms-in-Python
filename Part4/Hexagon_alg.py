# Python 3.11.0
import pygame
import math

WINDOW_WIDTH = 1320
WINDOW_HEIGHT = 1140
MAX1 = 11
MAX2 = 15
WAY_MAX_LENGTH = 50
SPRITE_SIZE = 150

White = (255, 255, 255)
Gray = (50, 50, 50)
DarkGreen = (0, 50, 0)
Green = (0, 150, 0)
LightGreen = (0, 255, 0)
Cyan = (0, 255, 255)
Red = (255, 0, 0)
DarkRed = (100, 0, 0)
Black = (0, 0, 0)
Yellow = (255, 255, 0)
TempColor = 0

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Построение маршрута движения из точки A в точку B на поле с шестигранными ячейками (Building way on field with hexagon cells)")
icon = pygame.image.load("icon.ico").convert_alpha()
surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
back = pygame.image.load("back.png").convert_alpha()
cursor = pygame.image.load("cursor.png").convert_alpha()
knight1 = pygame.image.load("crusader1.png").convert_alpha()
knight2 = pygame.image.load("crusader2.png").convert_alpha()
rock = pygame.image.load("rock.png").convert_alpha()
rock.set_colorkey((255, 0, 0))
font = pygame.font.SysFont('Tahoma', 24)
pygame.display.set_icon(icon)

text1 = "Левый клик мышкой - поставить точку назначения, правый клик мышкой - поставить/убрать блок (камень)"
text2 = "Shift - показать/убрать числовую волну, Ctrl - показать/убрать путь, Escape - выход из программы"
text3 = "Left mouse click - set destination point, right mouse click - set/remove block (rock)"
text4 = "Shift - show/hide number wave, Ctrl - show/hide way, Escape - exit the program"

start = 0
CURSOR_X = 0
CURSOR_Y = 0
NEAREST_TOP_INDEX_I = 0
NEAREST_TOP_INDEX_J = 0
top_start = 0
top_finish = 0
top_cursor = 0
top_next = 124
intermediate = 100
previous_intermediate = 100
turn_knight_right_left = 1 # 4 - поворот направо, - 4 - поворот налево
wave_length = 40
show_numbers = 0
show_cells = 1
Current_X = 0
Current_Y = 0
is_able_to_go = 0

# в С++ массивы выглядели так: int TOPS[MAX1][MAX2][2], TOPS2[MAX1 * MAX2 + 1][10], WAY[WAY_MAX_LENGTH];
TOPS = [[[0 for j in range(2)] for i in range(MAX2)] for k in range(MAX1)]
TOPS2 = [[0 for j in range(10)] for i in range(MAX1 * MAX2 + 1)]
WAY = [0 for i in range(WAY_MAX_LENGTH)]
# разъяснения касательно массива TOPS2:
# заполнение массива идет не с нулевой, но с первой строки
# первые шесть позиций - номера соседних ячеек, они не меняются в течение всей работы программы
# следующие две позиции - фактические координаты (x, y) центра ячейки, их нужно вычислить при первичном расчете графа, они тоже не меняются
# следующая позиция - расстояние от центра данной ячейки до центра ячейки назначения, если таковая выставлена
# последняя позиция - индекс ячейки, который высчитывается при построении числовой волны

warning = "bitmap not loaded"
Rules1 = "Кликните на зеленой области и удерживайте кнопку мыши нажатой."
Rules2 = "Теперь ведите курсором вниз."
Rules3 = "Отлично, вы сделали девушке приятно!"
Exit_programm = "Нажмите Escape для выхода из программы."

def MAKE_GRAPH():
    global Current_X, Current_Y
    i = 0
    j = 0
    shift_x = 0
    shift_y = 270
    finish = 0
    top_number = 1

    # вначале определим фактическое положение вершин в пространстве
    for i in range (0, MAX1):
        if i % 2 == 0: # четный ряд ячеек
            shift_x = 50
        if i % 2 != 0: # нечетный ряд ячеек
            shift_x = 10
        for j in range (0, MAX2):
            TOPS[i][j][0] = 70 + shift_x + j * 80
            TOPS[i][j][1] = shift_y + i * 80
            TOPS2[top_number][6] = TOPS[i][j][0]
            TOPS2[top_number][7] = TOPS[i][j][1]
            if top_number == top_start:
                Current_X = TOPS2[top_number][6]
                Current_Y = TOPS2[top_number][7]
            top_number += 1
	
    # теперь заполним массив TOPS2, в котором обозначаются соседние ячейки
    # важно! массив TOPS2 заполняется с первой строки, а не с нулевой
    for i in range (1, MAX1 * MAX2 + 1):
        finish = 0
        # первый случай - нечетный ряд, самая левая ячейка
        if (i - 1) % (2 * MAX2) == 0 and finish == 0:
            TOPS2[i][0] = i + 1
            if i < (MAX1 - 1) * MAX2:
                TOPS2[i][1] = i + MAX2
                TOPS2[i][2] = i + MAX2 + 1
                if i > MAX2:
                    TOPS2[i][3] = i - MAX2
                    TOPS2[i][4] = i - MAX2 + 1
            if i > (MAX1 - 1) * MAX2:
                TOPS2[i][1] = i - MAX2
                TOPS2[i][2] = i - MAX2 + 1
            finish = 1
	# второй случай - четный ряд, самая левая ячейка
        if (i - (MAX2 + 1)) % (2 * MAX2) == 0 and finish == 0:
            TOPS2[i][0] = i + 1
            TOPS2[i][1] = i - MAX2
            TOPS2[i][2] = i + MAX2
            finish = 1
	# третий случай - нечетный ряд, самая правая ячейка
        if (i + MAX2) % (2 * MAX2) == 0 and finish == 0:
            TOPS2[i][0] = i - 1
            if i < (MAX1 - 1) * MAX2:
                TOPS2[i][1] = i + MAX2
                if i > MAX2:
                    TOPS2[i][2] = i - MAX2
            if i > (MAX1 - 1) * MAX2:
                TOPS2[i][1] = i - MAX2
            finish = 1
        # четвертый случай - четный ряд, самая правая ячейка
        if i % (2 * MAX2) == 0 and finish == 0:
            TOPS2[i][0] = i - 1
            TOPS2[i][1] = i - MAX2 - 1
            TOPS2[i][2] = i - MAX2
            TOPS2[i][3] = i + MAX2 - 1
            TOPS2[i][4] = i + MAX2
            finish = 1
        # пятый случай - нечетный ряд, остальные случаи
        if (i - i % MAX2) % (2 * MAX2) == 0 and finish == 0:
            TOPS2[i][0] = i - 1
            TOPS2[i][1] = i + 1
            if i < (MAX1 - 1) * MAX2:
                TOPS2[i][2] = i + MAX2
                TOPS2[i][3] = i + MAX2 + 1
                if i > MAX2:
                    TOPS2[i][4] = i - MAX2
                    TOPS2[i][5] = i - MAX2 + 1;
            if i > (MAX1 - 1) * MAX2:
                TOPS2[i][2] = i - MAX2
                TOPS2[i][3] = i - MAX2 + 1
            finish = 1
        # шестой случай - четный ряд, остальные случаи
        if (i - i % MAX2) % (2 * MAX2) != 0 and finish == 0:
            TOPS2[i][0] = i - 1
            TOPS2[i][1] = i + 1
            TOPS2[i][2] = i - MAX2 - 1
            TOPS2[i][3] = i - MAX2
            TOPS2[i][4] = i + MAX2 - 1
            TOPS2[i][5] = i + MAX2
            finish = 1
            
def SEARCH_NEAREST_TOP_TO_CURSOR():
    global NEAREST_TOP_INDEX_I, NEAREST_TOP_INDEX_J, top_cursor
    i = 0
    j = 0
    minimum = 2000
    abs1 = 0
    abs2 = 0
    distance_from_cursor_to_top = 0
    for i in range (0, MAX1):
        for j in range (0, MAX2):
            abs1 = CURSOR_X - TOPS[i][j][0]
            abs2 = CURSOR_Y - TOPS[i][j][1]
            distance_from_cursor_to_top = int(math.sqrt(abs1 * abs1 + abs2 * abs2))
            if distance_from_cursor_to_top < minimum:
                minimum = distance_from_cursor_to_top

    for i in range (0, MAX1):
        for j in range (0, MAX2):
            abs1 = CURSOR_X - TOPS[i][j][0]
            abs2 = CURSOR_Y - TOPS[i][j][1]
            distance_from_cursor_to_top = int(math.sqrt(abs1 * abs1 + abs2 * abs2))
            if distance_from_cursor_to_top == minimum:
                break
        if distance_from_cursor_to_top == minimum:
            break
    NEAREST_TOP_INDEX_I = i
    NEAREST_TOP_INDEX_J = j
    top_cursor = i * MAX2 + j + 1

def MAKE_WAVE():
    global is_able_to_go
    i = 0
    j = 0
    current_top = 1
    temp = 0

    for i in range (1, MAX1 * MAX2 + 1):
        if TOPS2[i][9] != 999:
            TOPS2[i][8] = 0
            TOPS2[i][9] = 0
        
    # сначала присвиваем стартовой ячейке индекс 1
    TOPS2[top_start][9] = current_top
    
    # смотрим, с каким ячейками граничит текущая ячейка и ставим им индекс на единицу больший
    while current_top < wave_length:
        for i in range (1, MAX1 * MAX2 + 1):
            if TOPS2[i][9] == current_top:
                for j in range (0, 6):
                    temp = TOPS2[i][j]
                    if temp == 0:
                        break
                    if temp != 0 and TOPS2[temp][9] == 0:
                        TOPS2[temp][9] = current_top + 1
        current_top += 1

    is_able_to_go = 1
    
    if TOPS2[top_cursor][9] == 999 or TOPS2[top_cursor][9] == 0:
        is_able_to_go = 0

def BUILD_WAY():
    i = 0
    j = 0
    abs1 = 0
    abs2 = 0
    distance = 0
    min_index = 0
    count1 = 0
    way_count = 0
    min_distance = 0
    count2 = 0
    min_top_number = 0

    for i in range (0, WAY_MAX_LENGTH):
        WAY[i] = 0
        
    # вначале рассчитаем расстояние от центра каждой ячейки до центра ячейки назначения
    for i in range (1, MAX1 * MAX2 + 1):
        abs1 = TOPS2[i][6] - TOPS2[top_finish][6]
        abs2 = TOPS2[i][7] - TOPS2[top_finish][7]
        distance = int(math.sqrt(abs1 * abs1 + abs2 * abs2))
        TOPS2[i][8] = distance
        
    # теперь запустим цикл
    WAY[way_count] = top_finish
    way_count += 1
    min_index = 999
    while min_index > 1:
        # смотрим соседние ячейки, чтобы найти минимальный индекс
        for j in range (0, 6):
            if TOPS2[WAY[way_count - 1]][j] != 0 and TOPS2[TOPS2[WAY[way_count - 1]][j]][9] < min_index:
                min_index = TOPS2[TOPS2[WAY[way_count - 1]][j]][9]
	# теперь нужно понять, сколько ячеек с этим минимальным индексом граничат с данной ячейкой
        count1 = 0
        for j in range (0, 6):
            if TOPS2[WAY[way_count - 1]][j] != 0 and TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                count1 += 1
        # если ячейка всего одна, заносим ее в массив WAY, присваиваем ее min_index переменной current_index и начинаем цикл заново
        if count1 == 1:
            for j in range (0, 6):
                if TOPS2[WAY[way_count - 1]][j] != 0 and TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                    break
            WAY[way_count] = TOPS2[WAY[way_count - 1]][j]
            way_count += 1
            continue
	# если ячеек две и более, тогда смотрим, какая из них ближе к центру ячейки назначения
        if count1 > 1:
            min_distance = 10000
            for j in range (0, 6):
                if TOPS2[WAY[way_count - 1]][j] != 0:
                    if TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                        if TOPS2[TOPS2[WAY[way_count - 1]][j]][8] < min_distance:
                            min_distance = TOPS2[TOPS2[WAY[way_count - 1]][j]][8]
	    # теперь нужно понять, сколько ячеек с этой минимальной дистанцией граничат с данной ячейкой
            count2 = 0
            for j in range (0, 6):
                if TOPS2[WAY[way_count - 1]][j] != 0:
                    if TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                        if TOPS2[TOPS2[WAY[way_count - 1]][j]][8] == min_distance:
                            count2 += 1
	    # если ячейка всего одна, заносим ее в массив WAY, присваиваем ее min_index переменной current_index и начинаем цикл заново
            if count2 == 1:
                for j in range (0, 6):
                    if TOPS2[WAY[way_count - 1]][j] != 0:
                        if TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                            if TOPS2[TOPS2[WAY[way_count - 1]][j]][8] == min_distance:
                                break
                WAY[way_count] = TOPS2[WAY[way_count - 1]][j]
                way_count += 1
                continue
            # если ячеек две и более, тогда выбираем из них ячейку с минимальным номером вершины
            if count2 > 1:
                min_top_number = 999
                for j in range (0, 6):
                    if TOPS2[WAY[way_count - 1]][j] != 0:
                        if TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                            if TOPS2[TOPS2[WAY[way_count - 1]][j]][8] == min_distance:
                                if TOPS2[WAY[way_count - 1]][j] < min_top_number:
                                    min_top_number = TOPS2[WAY[way_count - 1]][j]
                for j in range (0, 6):
                    if TOPS2[WAY[way_count - 1]][j] != 0:
                        if TOPS2[TOPS2[WAY[way_count - 1]][j]][9] == min_index:
                            if TOPS2[TOPS2[WAY[way_count - 1]][j]][8] == min_distance:
                                if TOPS2[WAY[way_count - 1]][j] == min_top_number:
                                    break
                WAY[way_count] = TOPS2[WAY[way_count - 1]][j]
                way_count += 1
            
def TIMER_TICK():
    global top_start, top_finish, top_next, Current_X, Current_Y, intermediate, previous_intermediate, turn_knight_right_left
    
    SEARCH_NEAREST_TOP_TO_CURSOR()
    MAKE_WAVE()

    # если маршрут уже построен, то двигаем юнит вперед
    if WAY[0] != 0:
        previous_intermediate = intermediate
        if WAY[1] != 0:
            for i in range (1, WAY_MAX_LENGTH):
                if WAY[i] == top_start:
                    WAY[i] = 0
                    top_next = WAY[i - 1]
                    if TOPS2[top_next][6] > Current_X and TOPS2[top_next][7] < Current_Y:
                        intermediate = 117
                    if TOPS2[top_next][6] > Current_X and TOPS2[top_next][7] == Current_Y:
                        intermediate = 217
                    if TOPS2[top_next][6] > Current_X and TOPS2[top_next][7] > Current_Y:
                        intermediate = 317
                    if TOPS2[top_next][6] < Current_X and TOPS2[top_next][7] > Current_Y:
                        intermediate = 417
                    if TOPS2[top_next][6] < Current_X and TOPS2[top_next][7] == Current_Y:
                        intermediate = 517
                    if TOPS2[top_next][6] < Current_X and TOPS2[top_next][7] < Current_Y:
                        intermediate = 617
                    break            
        if WAY[1] == 0:
            top_next = top_finish
            WAY[0] = 0
            if TOPS2[top_next][6] > Current_X and TOPS2[top_next][7] < Current_Y:
                intermediate = 117
            if TOPS2[top_next][6] > Current_X and TOPS2[top_next][7] == Current_Y:
                intermediate = 217
            if TOPS2[top_next][6] > Current_X and TOPS2[top_next][7] > Current_Y:
                intermediate = 317
            if TOPS2[top_next][6] < Current_X and TOPS2[top_next][7] > Current_Y:
                intermediate = 417
            if TOPS2[top_next][6] < Current_X and TOPS2[top_next][7] == Current_Y:
                intermediate = 517
            if TOPS2[top_next][6] < Current_X and TOPS2[top_next][7] < Current_Y:
                intermediate = 617
        if previous_intermediate < 400 and intermediate >= 400:
            turn_knight_right_left = -4
        if previous_intermediate >= 400 and intermediate < 400:
            turn_knight_right_left = 4
        
    if turn_knight_right_left == 1 or turn_knight_right_left == -1:
        if intermediate % 100 != 0:
            intermediate -= 1
            if intermediate >= 100 and intermediate < 200:
                Current_X = TOPS2[top_start][6] + (16 - intermediate % 100) * (TOPS2[top_next][6] - TOPS2[top_start][6]) / 16
                Current_Y = TOPS2[top_start][7] - (16 - intermediate % 100) * (TOPS2[top_start][7] - TOPS2[top_next][7]) / 16
            if intermediate >= 200 and intermediate < 300:
                Current_X = TOPS2[top_start][6] + (16 - intermediate % 100) * (TOPS2[top_next][6] - TOPS2[top_start][6]) / 16
            if intermediate >= 300 and intermediate < 400:
                Current_X = TOPS2[top_start][6] + (16 - intermediate % 100) * (TOPS2[top_next][6] - TOPS2[top_start][6]) / 16
                Current_Y = TOPS2[top_start][7] + (16 - intermediate % 100) * (TOPS2[top_next][7] - TOPS2[top_start][7]) / 16
            if intermediate >= 400 and intermediate < 500:
                Current_X = TOPS2[top_start][6] - (16 - intermediate % 100) * (TOPS2[top_start][6] - TOPS2[top_next][6]) / 16
                Current_Y = TOPS2[top_start][7] + (16 - intermediate % 100) * (TOPS2[top_next][7] - TOPS2[top_start][7]) / 16
            if intermediate >= 500 and intermediate < 600:
                Current_X = TOPS2[top_start][6] - (16 - intermediate % 100) * (TOPS2[top_start][6] - TOPS2[top_next][6]) / 16
            if intermediate >= 600 and intermediate < 700:
                Current_X = TOPS2[top_start][6] - (16 - intermediate % 100) * (TOPS2[top_start][6] - TOPS2[top_next][6]) / 16
                Current_Y = TOPS2[top_start][7] - (16 - intermediate % 100) * (TOPS2[top_start][7] - TOPS2[top_next][7]) / 16
            if intermediate % 100 == 0 and WAY[0] == 0:
                top_finish = 0
                    
        if intermediate % 100 == 0:
            for i in range (1, WAY_MAX_LENGTH):
                if WAY[i] == 0:
                    WAY[i - 1] = 0
                    break

            top_start = top_next
            Current_X = TOPS2[top_start][6]
            Current_Y = TOPS2[top_start][7]        
            if top_finish != 0:
                MAKE_WAVE()
                BUILD_WAY()

def main():
    global start, top_start, top_finish, CURSOR_X, CURSOR_Y, TempColor, show_numbers, show_cells, turn_knight_right_left
    i = 0
    j = 0
    k = 0
    X = 0
    Y = 0
    a = 0
    b = 0
    c = 0
    number = 0
    finish = 0
    
    run = True

    while run:
        if start == 0:
            clock = pygame.time.Clock()
            # заполняем граф и массив вершин
            MAKE_GRAPH()
            # часть ячеек заблокируем
            TOPS2[37][9] = 999
            TOPS2[52][9] = 999
            TOPS2[66][9] = 999
            TOPS2[99][9] = 999
            TOPS2[115][9] = 999
            TOPS2[130][9] = 999
            TOPS2[146][9] = 999
            pygame.mouse.set_visible(False)
            start = 1
        
        window.blit(back, (0, 0))
        surface.blit(back, (0, 0))

        a = 57 # сторона равносторонней шестигранной ячейки
        b = int(a / 1.414) # высота равностороннего треугольника-сегмента шестигранной ячейки
        c = 5

        for i in range (0, MAX1):
            for j in range (0, MAX2):
                X = TOPS[i][j][0]
                Y = TOPS[i][j][1]

                points = [(X, Y - a), (X + b, Y - a / 2 + c), (X + b, Y + a / 2 - c), (X, Y + a), (X - b, Y + a / 2 - c), (X - b, Y - a / 2 + c)]
                    
                TempColor = Gray
                    
                # если ячейка является блоком - пока пропустим ее
                if TOPS2[i * MAX2 + j + 1][9] == 999:
                    continue

                if show_cells == 1:
                    
                    # если ячейка входит в маршрут движения - темно-красным
                    for k in range (0, WAY_MAX_LENGTH):
                        if WAY[k] == 0:
                            break
                        if WAY[k] == i * MAX2 + j + 1:
                            TempColor = DarkRed
                            break

                    # если ячейка является началом маршрута - заливаем циановым
                    if i * MAX2 + j + 1 == top_start:
                        TempColor = Cyan

                # если ячейка является концом маршрута - заливаем красным
                if i * MAX2 + j + 1 == top_finish:
                    TempColor = Red

                # ну зальем уже наконец:
                pygame.draw.polygon(surface, TempColor, points)

		# рисуем границы ячейки
                pygame.draw.line(surface, Green, points[0], points[1], 3)
                pygame.draw.line(surface, Green, points[1], points[2], 3)
                pygame.draw.line(surface, Green, points[2], points[3], 3)
                pygame.draw.line(surface, Green, points[3], points[4], 3)
                pygame.draw.line(surface, Green, points[4], points[5], 3)
                pygame.draw.line(surface, Green, points[5], points[0], 3)
                
                if show_numbers == 1:
                    if TOPS2[i * MAX2 + j + 1][9] > 0 and TOPS2[i * MAX2 + j + 1][9] != 999:
                        number = TOPS2[i * MAX2 + j + 1][9]
                        if number < 10:
                            text = font.render(str(number), True, White)
                            surface.blit(text, (X - 5, Y - 15))
                        if number >= 10:
                            text = font.render(str(number), True, White)
                            surface.blit(text, (X - 12, Y - 15))
                        #text = font.render(str(i * MAX2 + j + 1), True, (0, 0, 255))
                        #window.blit(text, (X - 15, Y + 8))

                # отметим положение курсора:
                X = TOPS[NEAREST_TOP_INDEX_I][NEAREST_TOP_INDEX_J][0]
                Y = TOPS[NEAREST_TOP_INDEX_I][NEAREST_TOP_INDEX_J][1]

                if is_able_to_go == 0:
                    TempColor = Red
                if is_able_to_go == 1:
                    TempColor = LightGreen
                points = [(X, Y - a), (X + b, Y - a / 2 + c), (X + b, Y + a / 2 - c), (X, Y + a), (X - b, Y + a / 2 - c), (X - b, Y - a / 2 + c)]
                pygame.draw.line(surface, TempColor, points[0], points[1], 5)
                pygame.draw.line(surface, TempColor, points[1], points[2], 5)
                pygame.draw.line(surface, TempColor, points[2], points[3], 5)
                pygame.draw.line(surface, TempColor, points[3], points[4], 5)
                pygame.draw.line(surface, TempColor, points[4], points[5], 5)
                pygame.draw.line(surface, TempColor, points[5], points[0], 5)

        surface.set_alpha(120)
        window.blit(surface, (0, 0))
        
        # расставим камни (блокирующие ячейки)
        for i in range (0, MAX1):
            for j in range (0, MAX2):
                X = TOPS[i][j][0]
                Y = TOPS[i][j][1]
                if TOPS2[i * MAX2 + j + 1][9] == 999:
                    window.blit(rock, (X - 35, Y - 50))
                
        if turn_knight_right_left == 1 or turn_knight_right_left == -1:
            new_surf1 = pygame.transform.chop(knight1, pygame.Rect((0, 0, (17 - intermediate % 100) * SPRITE_SIZE, 0)))
            new_surf2 = pygame.transform.chop(new_surf1, pygame.Rect((SPRITE_SIZE, 0, new_surf1.get_width(), 0)))
            if intermediate % 100 == 0:
                new_surf1 = pygame.transform.chop(knight1, pygame.Rect((SPRITE_SIZE, 0, knight1.get_width(), 0)))
                new_surf2 = new_surf1
            if intermediate < 400:                
                new_surf3 = new_surf2
            if intermediate >= 400:
                new_surf3 = pygame.transform.flip(new_surf2, True, False)                
                    
            scaled_image = pygame.transform.scale(new_surf3, (SPRITE_SIZE * 1.5, SPRITE_SIZE * 1.5))
            window.blit(scaled_image, (Current_X - 115, Current_Y - 160))
                
        if turn_knight_right_left > 1 or turn_knight_right_left < -1:
            if turn_knight_right_left > 1:
                new_surf1 = pygame.transform.chop(knight2, pygame.Rect((0, 0, (4 - turn_knight_right_left) * SPRITE_SIZE, 0)))
                new_surf2 = pygame.transform.chop(new_surf1, pygame.Rect((SPRITE_SIZE, 0, new_surf1.get_width(), 0)))
                new_surf3 = pygame.transform.flip(new_surf2, True, False)
                turn_knight_right_left -= 1
            if turn_knight_right_left < -1:
                new_surf1 = pygame.transform.chop(knight2, pygame.Rect((0, 0, (4 + turn_knight_right_left) * SPRITE_SIZE, 0)))
                new_surf2 = pygame.transform.chop(new_surf1, pygame.Rect((SPRITE_SIZE, 0, new_surf1.get_width(), 0)))
                new_surf3 = new_surf2               
                turn_knight_right_left += 1
                
            scaled_image = pygame.transform.scale(new_surf3, (SPRITE_SIZE * 1.5, SPRITE_SIZE * 1.5))
            scaled_image.set_colorkey((255, 0, 0))
            window.blit(scaled_image, (Current_X - 115, Current_Y - 160))
            
        # отобразим текстовые надписи
        text = font.render(text1, True, Yellow)
        window.blit(text, (20, 10))
        text = font.render(text2, True, Yellow)
        window.blit(text, (20, 35))

        text = font.render(text3, True, Yellow)
        window.blit(text, (20, 85))
        text = font.render(text4, True, Yellow)
        window.blit(text, (20, 110))
        
        # нарисуем курсор
        window.blit(cursor, (CURSOR_X - 50, CURSOR_Y - 50))
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:                    
                if event.key == pygame.K_ESCAPE:
                    run = False
                if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                    finish = 0
                    if show_numbers == 0:
                        show_numbers = 1
                        finish = 1
                    if show_numbers == 1 and finish == 0:
                        show_numbers = 0
                if event.key == pygame.K_LCTRL or event.key == pygame.K_RCTRL:
                    finish = 0
                    if show_cells == 0:
                        show_cells = 1
                        finish = 1
                    if show_cells == 1 and finish == 0:
                        show_cells = 0
            elif event.type == pygame.MOUSEMOTION:
                CURSOR_X = event.pos[0]
                CURSOR_Y = event.pos[1]
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and TOPS2[top_cursor][9] != 0 and TOPS2[top_cursor][9] != 999 and top_start != top_cursor:
                    top_finish = top_cursor
                if event.button == 3:
                    finish = 0
                    if TOPS2[top_cursor][9] != 999:
                        TOPS2[top_cursor][9] = 999
                        finish = 1
                    if TOPS2[top_cursor][9] == 999 and finish == 0:
                        TOPS2[top_cursor][9] = 0
                   
        clock.tick(20)        
        TIMER_TICK()
        
    pygame.quit()

if __name__ == "__main__":
    main()
