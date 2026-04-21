В папке Part1 находится программа построения маршрута методом волнового алгоритма Ли. Маршрут можно строить двумя 
способами - ортогональным и диагональным. Также в программе реализована проверка на тот случай, если пользователь 
захочет провести маршрут в замкнутую блоками область. Подробнее о волновом алгоритме Ли смотрите в Википедии.

В папке Part2 находится программа построения маршрута по пересеченной местности. Карта местности так же, как и в
предыдущем случае, представляется в виде двумерного массива, но теперь каждой ячейке присвоен новый параметр - 
проходимость (иногда в интернете его также называют - вес ячейки). Алгоритм программы выбирает те ячейки,
которые, с одной стороны, не удлинят маршрут, а с другой, будут иметь наилучшую проходимость.

В папке Part3 находится пример использования волнового алгоритма в компьютерной игре. Маршрут можно строить
тремя способами - ортогональным, диагональным и комбинированныи. У всех способов есть свои недостатки. 
Ортогональный не построит кратчайшего маршрута. Диагональный алгоритм такой маршрут построит, но в некоторых случаях фигурка (спрайт) перемещаемого персонажа будет проходить через край блокирующей текстуры (изображение дерева), 
что не особенно приятно для глаза. Комбинированный маршрут все эти проблемы решает, но в некоторых случаях может зациклиться. Доработка таких алгоритмов - это "ноу-хау" каждого игрового разработчика, которое не всегда выкладывается
в интернете в формате open source.

В папке Part4 находится еще один волновой алгоритм, но теперь для поля с ячейками в форме правильного шестигранника (гексагон). Такое поле представляется вначале в виде графа, а затем кодируется в массивы. Числовую волну на таком 
поле строить проще, чем в предыдущих случаях, поскольку она строится единственным способом и всегда покажет кратчайший маршрут.


Folder Part1 contains a program for building a route using the Lee wave algorithm. There are two ways to set a route -
orthogonal and diagonal. The program also implements a check in case the user wants to take a route to an area 
enclosed by blocks. For more information about the Lee wave algorithm, see Wikipedia.

Folder Part2 contains a program for building a route through rough terrain. As in the previous case, the terrain map 
is represented as a two-dimensional array, but now each cell has a new parameter called "passability" (sometimes it 
also called "cell weight" in the internet). The program's algorithm selects cells that, on the one hand, do not extend
the route and, on the other hand, have the best passability.

Folder Part3 contains an example of using a wave algorithm in a computer game. There are three ways to build a route: orthogonal, diagonal, and combined. All methods have their drawbacks. An orthogonal one will not plot the shortest route. The diagonal algorithm will build such a route, but in some cases the figure (sprite) of the character will 
pass through the edge of the blocking texture (the image of a tree), which is not particularly pleasing to the eye. 
The combined route solves all these problems, but in some cases it can get looped. Development of such algorithms 
is the "know-how" of each game developer, which is not always available in the internet in open source format.

Folder Part4 contains another wave algorithm, but this time for a field with cells in the shape of a hexagon. Such 
field is first represented as a graph and then encoded into arrays. Building a numerical wave on this field is easier than in previous cases, as it can be done in a single way and will always show the shortest route.