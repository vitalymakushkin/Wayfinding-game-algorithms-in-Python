# Python 3.11.0
import pygame

WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 1160
STEP = 20
MAX = 50
MAX_WAY_LENGTH = 999

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
MAGENTA = (255, 0, 255)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Волновой алгоритм Ли (Lee wave algorithm, Python 3.11.0)")
icon = pygame.image.load("icon.ico").convert_alpha()
font1 = pygame.font.SysFont('Tahoma', 18)
font2 = pygame.font.SysFont('Tahoma', 11)
pygame.display.set_icon(icon)

Text1_r = "Кликните левой кнопкой мыши, чтобы поставить точку назначения"
Text2_r = "Кликните правой кнопкой мыши, чтобы поставить или убрать блоки"
Text3_r = "Построенный путь отмечен малиновым цветом"
Text4_r = "Нажмите Shift, чтобы включить / выключить движение по диагонали"
Text5_r = "Нажмите Enter, чтобы показать / убрать числовую волну"
Text6_r = "Нажмите Space, чтобы включить / выключить паузу"
Text7_r = "Нажмите Escape, чтобы выйти из программы"

Text1_e = "Click left mouse button to set destination point"
Text2_e = "Click right mouse button to set or remove blocks"
Text3_e = "Calculated way is colored in magenta"
Text4_e = "Press Shift to enable / disable moving by diagonal"
Text5_e = "Press Enter to show / hide number wave"
Text6_e = "Press Space to enable / disable pause"
Text7_e = "Press Escape to exit program"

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
diagonal = 0
pause = 0
is_able_to_go = 1

WAY = [[0 for j in range(2)] for i in range(MAX_WAY_LENGTH)]

FIELD = [
	[ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ],
	[ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 ]
]

FIELD_TEMP = [[0 for j in range(MAX)] for i in range(MAX)]

def CHECK_WAVE1():
    global is_able_to_go
    i = 0
    j = 0
    count = 1
    changes = 0
    finish = 0

    # заполняем поле проверочной ортогональной числовой волной
    # 1 - местоположение курсора, 999 - блок
    for i in range (0, MAX):
        for j in range (0, MAX):
                  if FIELD_TEMP[i][j] != 999:
                      FIELD_TEMP[i][j] = 0
                      
    if FIELD_TEMP[PtX][PtY] != 999:
        FIELD_TEMP[PtX][PtY] = 1

    while True:
        changes = 0
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD_TEMP[i][j] == count:
                    if i > 0 and FIELD_TEMP[i - 1][j] == 0:
                        FIELD_TEMP[i - 1][j] = count + 1
                        changes = 1
                    if i < MAX - 1 and FIELD_TEMP[i + 1][j] == 0:
                        FIELD_TEMP[i + 1][j] = count + 1
                        changes = 1
                    if j > 0 and FIELD_TEMP[i][j - 1] == 0:
                        FIELD_TEMP[i][j - 1] = count + 1
                        changes = 1
                    if j < MAX - 1 and FIELD_TEMP[i][j + 1] == 0:
                        FIELD_TEMP[i][j + 1] = count + 1
                        changes = 1
                    if i > 0 and i == CurrentX - 1 and j == CurrentY:
                        finish = 1
                    if i < MAX - 1 and i == CurrentX + 1 and j == CurrentY:
                        finish = 1
                    if j > 0 and i == CurrentX and j == CurrentY - 1:
                        finish = 1
                    if j < MAX - 1 and i == CurrentX and j == CurrentY + 1:
                        finish = 1
                if finish == 1:
                    break
            if finish == 1:
                break
        count += 1
        if finish == 1:
            is_able_to_go = 1
            break
        if finish == 0 and changes == 0:
            is_able_to_go = 0
            break

def CHECK_WAVE2():
    global is_able_to_go
    i = 0
    j = 0
    count = 1
    changes = 0
    finish = 0

    # заполняем поле проверочной диагональной числовой волной
    # 1 - местоположение курсора, 999 - блок
    for i in range (0, MAX):
        for j in range (0, MAX):
                  if FIELD_TEMP[i][j] != 999:
                      FIELD_TEMP[i][j] = 0
                      
    if FIELD_TEMP[PtX][PtY] != 999:
        FIELD_TEMP[PtX][PtY] = 1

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
                    if i > 0 and j > 0 and i == CurrentX - 1 and j == CurrentY - 1:
                        finish = 1
                    if j > 0 and i == CurrentX and j == CurrentY - 1:
                        finish = 1
                    if i < MAX - 1 and j > 0 and i == CurrentX + 1 and j == CurrentY - 1:
                        finish = 1
                    if i < MAX - 1 and i == CurrentX + 1 and j == CurrentY:
                        finish = 1
                    if i > 0 and j > 0 and i == CurrentX + 1 and j == CurrentY + 1:
                        finish = 1
                    if j < MAX - 1 and i == CurrentX and j == CurrentY + 1:
                        finish = 1
                    if i > 0 and j < MAX - 1 and i == CurrentX - 1 and j == CurrentY + 1:
                        finish = 1
                    if i > 0 and i == CurrentX - 1 and j == CurrentY:
                        finish = 1
                if finish == 1:
                    break
            if finish == 1:
                break
        count += 1
        if changes == 0 or finish == 1:
            break
        
def FIND_WAY_ORTOGONAL():
    i = 0
    j = 0
    count = 1
    changes = 0
    minimum = 0
    finish = 0
    
    neighbours = [0 for j in range(4)]
    WAY_TEMP = [[0 for j in range(2)] for i in range(MAX_WAY_LENGTH)]

    # заполняем поле ортогональной числовой волной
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

    # заполняем поле диагональной числовой волной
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
    global CurrentX, CurrentY
    window.fill(WHITE)

    # разлиновываем поле
    for i in range (0, MAX + 1):
        pygame.draw.line(window, BLACK, (i * STEP, 0), (i * STEP, MAX * STEP))
        pygame.draw.line(window, BLACK, (0, i * STEP), (MAX * STEP, i * STEP))

    # ставим блоки
    for i in range (0, MAX):
        for j in range (0, MAX):
            if FIELD[i][j] == 999:
                pygame.draw.rect(window, BLACK, (i * STEP, j * STEP, STEP, STEP))
                
    # показать маршрут движения
    if FinishX != CurrentX or FinishY != CurrentY:

	# ставим конечную точку
        pygame.draw.rect(window, RED, (FinishX * STEP, FinishY * STEP, STEP + 1, STEP + 1))

        CurrentX = WAY[0][0]
        CurrentY = WAY[0][1]
        for i in range (0, MAX_WAY_LENGTH - 1):
            if WAY[i + 1][0] == 0 and WAY[i + 1][1] == 0:
                break
            pygame.draw.rect(window, MAGENTA, (WAY[i][0] * STEP + 4, WAY[i][1] * STEP + 4, STEP - 8, STEP - 8))

    # ставим начальную точку
    pygame.draw.rect(window, GREEN, (CurrentX * STEP, CurrentY * STEP, STEP + 1, STEP + 1))

    # рисуем квадратик пользовательского ввода
    pygame.draw.rect(window, MAGENTA, (PtX * STEP - 1, PtY * STEP - 1, STEP + 3, STEP + 3), 4)
             
    # показать числовую волну
    hundreds = 0
    decimals = 0
    if show_numbers == 1:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] != 999:
                    if FIELD[i][j] >= 100:
                        hundreds = int(FIELD[i][j] / 100)
                        text1 = font2.render(str(hundreds), True, BLACK)
                        window.blit(text1, (i * STEP + 1, j * STEP + 1))
                    if FIELD[i][j] >= 10:
                        decimals = int((FIELD[i][j] - hundreds * 100) / 10)
                        text1 = font2.render(str(decimals), True, BLACK)
                        window.blit(text1, (i * STEP + 7, j * STEP + 1))
                    if FIELD[i][j] >= 0:
                        text1 = font2.render(str(int(FIELD[i][j] % 10)), True, BLACK)
                        window.blit(text1, (i * STEP + 13, j * STEP + 1))                    

    text1 = font1.render(Text1_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 10))
    text1 = font1.render(Text2_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 30))
    text1 = font1.render(Text3_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 50))
    text1 = font1.render(Text4_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 70))
    text1 = font1.render(Text5_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 90))
    text1 = font1.render(Text6_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 110))
    text1 = font1.render(Text7_r, True, BLACK)
    window.blit(text1, (10, MAX * STEP + 130))

    text1 = font1.render(Text1_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 10))
    text1 = font1.render(Text2_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 30))
    text1 = font1.render(Text3_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 50))
    text1 = font1.render(Text4_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 70))
    text1 = font1.render(Text5_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 90))
    text1 = font1.render(Text6_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 110))
    text1 = font1.render(Text7_e, True, BLACK)
    window.blit(text1, (650, MAX * STEP + 130))
    
    pygame.display.update()
    
def TIMER_TICK():
    global clear_field
    
    if diagonal == 0:
        CHECK_WAVE1()
    if diagonal == 1:
        CHECK_WAVE2()
        
    if FinishX != CurrentX or FinishY != CurrentY:
        if diagonal == 0:
            FIND_WAY_ORTOGONAL()
        if diagonal == 1:
            FIND_WAY_DIAGONAL()

    # при достижении точки назначения на всякий случай очистим поле от всяких остаточных чисел
    if FinishX == CurrentX and FinishY == CurrentY and clear_field == 0:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] != 999:
                    FIELD[i][j] = 0
        clear_field = 1 # очистка поля выполнена, чтобы не делать эту процедуру всякую итерацию тамера

    DRAW_VIEW()
    
def main():
    global start_game, diagonal, show_numbers, pause, PtX, PtY, FinishX, FinishY, clear_field 
    i = 0
    j = 0
    finish = 0
    
    run = True
    
    if start_game == 0:
        for i in range (0, MAX):
            for j in range (0, MAX):
                if FIELD[i][j] == 1:
                    FIELD[i][j] = 999
                    FIELD_TEMP[i][j] = 999
                    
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
                    if diagonal == 0:
                        diagonal = 1
                        finish = 1
                    if diagonal == 1 and finish == 0:
                        diagonal = 0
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
                    if FIELD[PtX][PtY] != 999 and is_able_to_go == 1:
                        FinishX = PtX
                        FinishY = PtY
                        clear_field = 0
                if event.button == 3:
                    finish = 0
                    if FIELD[PtX][PtY] == 0:
                        if PtX != CurrentX or PtY != CurrentY:
                            FIELD[PtX][PtY] = 999
                            FIELD_TEMP[PtX][PtY] = 999
                            finish = 1
                    if FIELD[PtX][PtY] == 999 and finish == 0:
                        FIELD[PtX][PtY] = 0
                        FIELD_TEMP[PtX][PtY] = 0

        if pause == 0:           
            clock.tick(20)
            TIMER_TICK()
        
    pygame.quit()

if __name__ == "__main__":
    main()
