from abc import abstractmethod


class BaseChesspiece:
    def __init__(self, parcolor, parname, parsymbol, paridentifier, parposition):
        self.is_alive = True
        self._color = parcolor
        self._name = parname
        self._symbol = parsymbol
        self._identintifier = paridentifier
        self._position = parposition

    @property
    def color(self):
        return self._color
    
    @color.setter
    def color(self, value):
        self._color = value

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value

    @property
    def symbol(self):
        return self._symbol
    
    @symbol.setter
    def symbol(self, value):
        self._symbol = value

    @property
    def identifier(self):
        return self._identifier
    
    @identifier.setter
    def identifier(self, value):
        self._identifier = value

    @property
    def position(self):
        return self._position
    
    @position.setter
    def position(self, value):
        self._position = value

    @abstractmethod
    def move(self, value):
        pass
    
    @abstractmethod
    def die(self):
        self.is_alive = not self.is_alive

    def __str__(self):
        return f"{self._color} {self._symbol} {self._identifier}"
    def __repr__(self):
        return f"{self._color} {self._symbol} {self._identifier}"

class Pawn(BaseChesspiece):
    def __init__(self, parcolor, paridentifier, parposition):
        super().__init__(parcolor, "Pawn", "-", paridentifier, parposition)

    def move(self, value):
        print(f"Pawn moves one position forward")
    def die(self):
        super().die()

class Rook(BaseChesspiece):
    def __init__(self, parcolor, paridentifier, parposition):
        super().__init__(parcolor, "Rook", "R", paridentifier, parposition)

    def move(self, value):
        if self._position[0] == value[0] or self._position[1] == value[1]:
            self._position = value

    def die(self):
        super().die()

class Bishop(BaseChesspiece):
    def __init__(self, parcolor, paridentifier, parposition):
        super().__init__(parcolor, "Bishop", "B", paridentifier, parposition)

    def move(self, value):
        print(f"Bishop moved to {value}") 
        self._position = value

    def die(self):
        super().die()

class Queen(BaseChesspiece):
    def __init__(self, parcolor, paridentifier, parposition):
        super().__init__(parcolor, "Queen", "Q", paridentifier, parposition)

    def move(self, value):
        print(f"Queen moved to {value}") 
        self._position = value

    def die(self):
        super().die()

class King(BaseChesspiece):
    def __init__(self, parcolor, paridentifier, parposition):
        super().__init__(parcolor, "King", "K", paridentifier, parposition)

    def move(self, value):
        print(f"King moved to {value}") 
        self._position = value

    def die(self):
        super().die()

class Knight(BaseChesspiece):
    def __init__(self, parcolor, paridentifier, parposition):
        super().__init__(parcolor, "Knight", "N", paridentifier, parposition)

    def move(self, value):
        print(f"Knight moved to {value}") 
        self._position = value

    def die(self):
        super().die()
