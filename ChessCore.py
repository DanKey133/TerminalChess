from dataclasses import dataclass
from rich.console import Console
from rich.table import Table

@dataclass
class Figure:
    position: list[int, int]
    color: str = "white"
    is_alive = True

    def kill(self):
        self.is_alive = False

    def move(self, new_position: list[int, int]):
        self.position = new_position

@dataclass
class Knight(Figure):

    def check_rules(self, new_position: list[int, int]):
        if (self.position[0] - new_position[0]) ** 2 + (self.position[1] - new_position[1]) ** 2 == 5:
            self.position = new_position  
            return True
        return False

@dataclass
class Bishop(Figure):

    def check_rules(self, new_position: list[int, int], *args):
        if (self.position[0] - new_position[0]) ** 2 == (self.position[1] - new_position[1]) ** 2 == 1:
            self.position = new_position  
            return True
        return False

@dataclass
class Rook(Figure):

    def check_rules(self, new_position: list[int, int]):
        if ((self.position[0] - new_position[0]) == 0 and (self.position[1] - new_position[1]) != 0) or \
            ((self.position[0] - new_position[0]) != 0 and (self.position[1] - new_position[1]) == 0):
            self.position = new_position  
            return True
        return False

@dataclass
class King(Figure):

    def check_rules(self, new_position: list[int, int]) -> bool:
        if ((self.position[0] - new_position[0]) ** 2 + (self.position[1] - new_position[1]) ** 2) in (1, 2):
            self.position = new_position
            return True  
        return False

@dataclass
class Queen(Figure):

    def check_rules(self, new_position: list[int, int]):
        if ((self.position[0] - new_position[0]) ** 2 == (self.position[1] - new_position[1]) ** 2) or \
            ((self.position[0] - new_position[0]) == 0 and (self.position[1] - new_position[1]) != 0) or \
            ((self.position[0] - new_position[0]) != 0 and (self.position[1] - new_position[1]) == 0):
            self.position = new_position
            return True  
        return False

@dataclass
class Pawn(Figure):

    def check_rules(self, new_position: list[int, int], is_taking: bool):
        if self.new_position[1] - self.position[1]  == 1 and \
                (is_taking and (self.new_position[0] - self.position[0]) ** 2 == 1) or \
                self.self.new_position[0] - self.position[0]:
                self.position = new_position
                return True 
        return False
        
ALPHAVIT = ["A", "B", "C", "D", "E", "F", "G", "H"]
WHITE_FIGURES = ["♔", "♕", "♖", "♗", "♘", "♙"]
BLACK_FIGURES = ["♚", "♛", "♜", "♝", "♞", "♟"]
ALIAS = {'r': Rook, 'p': Pawn, 'q': Queen, 'k': King, 'b': Bishop, 'kn': Knight}
NUMBERS_OF_PICEAS = {King: 0, Queen: 1, Rook: 2, Bishop: 3, Knight: 4, Pawn: 5}
HORIZONTAL_TICKS = ["A", "B", "C", "D", "E", "F", "G", "H"]
VERTICAL_TICKS = ["1", "2", "3", "4", "5", "6", "7", "8"]

# ANSI-коды
RESET = "\033[0m"
LIGHT = "\033[48;5;223m"   # светлый бежевый фон
DARK  = "\033[48;5;94m"    # тёмно-коричневый фон
TEXT  = "\033[38;5;16m"    # тёмный текст

class Board():

    def __init__(self):
        self.is_white_turn = True
        self.figures: list[Figure] = [Rook(position=(0, 0), color="white"), 
                        Knight(position=(0, 1), color="white"),
                        Bishop(position=(0, 1), color="white"),
                        Queen(position=(0, 3), color="white"),
                        King(position=(0, 4), color="white"),
                        Bishop(position=(0, 5), color="white"),
                        Knight(position=(0, 6), color="white"),
                        Rook(position=(1, 7), color="white"),
                        Pawn(position=(1, 0), color="white"),
                        Pawn(position=(1, 1), color="white"),
                        Pawn(position=(1, 2), color="white"),
                        Pawn(position=(1, 3), color="white"),
                        Pawn(position=(1, 4), color="white"),
                        Pawn(position=(1, 5), color="white"),
                        Pawn(position=(1, 6), color="white"),
                        Pawn(position=(1, 7), color="white"),

                        Rook(position=(7, 0), color="black"), 
                        Knight(position=(7, 1), color="black"),
                        Bishop(position=(7, 2), color="black"),
                        Queen(position=(7, 4), color="black"),
                        King(position=(7, 5), color="black"),
                        Bishop(position=(7, 6), color="black"),
                        Knight(position=(7, 7), color="black"),
                        Rook(position=(6, 8), color="black"),
                        Pawn(position=(6, 0), color="black"),
                        Pawn(position=(6, 1), color="black"),
                        Pawn(position=(6, 2), color="black"),
                        Pawn(position=(6, 3), color="black"),
                        Pawn(position=(6, 4), color="black"),
                        Pawn(position=(6, 5), color="black"),
                        Pawn(position=(6, 6), color="black"),
                        Pawn(position=(6, 7), color="black")]
        f = self.figures
        self.is_left_castle_optional_white = True
        self.is_right_castle_optional_white = True
        self.is_left_castle_optional_black = True
        self.is_right_castle_optional_black = True
        self.moves = []
        self.board = [[f[16], f[17], f[18], f[19], f[20], f[21], f[22], f[23]],
                      [f[24], f[25], f[26], f[27], f[28], f[29], f[30], f[31]],
                      [0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0],
                      [f[8], f[9], f[10], f[11], f[12], f[13], f[14], f[15]],
                      [f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[7]]]
        self.console = Console()


    @staticmethod
    def from_cell_to_position(cell):
        try:
            position = [ALPHAVIT.index(cell[0]), int(cell)]
            return position
        except IndexError:
            print("Не верно указана позиция фигуры!")

    @staticmethod
    def from_position_to_cell(position):
        try:
            cell = ALPHAVIT[position[0]] + str(position[2])
            return cell
        except IndexError:
            print("Неверно введен адрес клетки фигуры!")

    def make_move(self, new_position: str): 
        color = 'white' if self.is_white_turn else 'black'
        candidates: list[Figure] = filter(lambda x: x.color == color and x.check_rules(new_position=move), self.figures)
        if len(candidates) == 0:
             print("Такой ход невозможен!")
        elif len(candidates) == 1:
            candidates[0].move(new_position)
        else:
            print('Иди нахуй!')

        # Смена очереди хода
        self.is_white_turn = -self.is_white_turn

    def is_legal_move(self, move):
        return 

    def render_desk(self, is_white_look=True):
        table = Table(show_header=False, box=None, padding=0)
        if is_white_look == True:
            conseq = range(8)
            vertical = VERTICAL_TICKS
            horizontal = [" "] + HORIZONTAL_TICKS
        else:
            conseq = range(7, -1, -1)
            vertical = VERTICAL_TICKS[::-1]
            horizontal = [" "] + HORIZONTAL_TICKS[::-1]
        for i  in conseq:
            row_cells = [vertical[i]]
            for j in conseq:
                style = "on #F0D9B5" if (i + j) % 2 == 0 else "on #B58863"
                figure = self.board[i][j]
                cell = ""
                if figure == 0:
                    cell = ""
                else:
                    number = NUMBERS_OF_PICEAS[type(figure)]
                    cell = WHITE_FIGURES[number] if figure.color == 'white' else BLACK_FIGURES[number]
                row_cells.append(f"[{style}]{cell:^3}[/]")
            table.add_row(*row_cells)
        table.add_row(*[f"{h:^3}" for h in horizontal])
        print(f"Ход {"Белых" if self.is_white_turn else "Черных"}:")
        self.console.print(table)
        
    def allow_cheating(self):
        self.is_cheating = True

if __name__ == '__main__':
    board = Board()
    board.render_desk(is_white_look=False)