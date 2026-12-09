"""
Adam Odeh 2026-11-16

filen graphics ansvarar för att skapa det grafiska användargränssnittet för labyrinten.

källor:
https://docs.python.org/3/library/tkinter.html#tkinter.Frame - för grafiska användargränssnittet
https://stackoverflow.com/questions/26168967/invalid-command-name-while-executing-after-script - för exempel 
på hur man löser en bugg med stängningen av ett fönster under körandet


"""


from tkinter import *
from algorithm import create_solvers

LENGTH = 600
UPDATE_SPEED = 100
WINDOW_SIZE = "1200x700"


class Maze_frame(Frame):
    """
    Denna klass ansvarar för varje frame för labyrintvyobjekten. Den ärver även från klassen Frame
    """

    def __init__(self, position, maze, strategy, after_id):
        """
        Konstruktorn ger nödvändiga attribut för objekten i klassen
        inparameter: position, maze, strategy, after_id (tupel, matris, str, str|int)
        return: None
        """

        super().__init__()
        self.square_length = (LENGTH/(len(maze)))
        self.strategy = strategy
        self.position = position
        self.after_id = after_id
        self.frame()
        self.maze_grid(maze)
        self.create_solver_marker()




    def frame(self):
        """
        Metoden frame ansvarar för att skapa attributen, text (label), och vy (canvas), för objektet
        inparameter: None
        return: None
        """

        self.label = Label(self)
        self.label.grid(row = 0)

        self.canvas = Canvas(self, width = LENGTH, height = LENGTH, bg = "black")
        self.canvas.grid(row = 1)


    def step_counter(self, step_count):
        """
        Metoden step_counter ansvarar för att ge och ändra värdet på attributet label
        inparameter: step_count (int)
        return: None
        """

        strategy = self.strategy
        self.label.config(text = strategy + " step count =  " + str(step_count), fg = "black", font = 18)


    def create_solver_marker(self):
        """
        Metoden ansvarar för att skapa markören för varje lösare
        inparameter: None
        return: None
        """

        position = self.position
        self.box = self.canvas.create_rectangle(
        position[1] * self.square_length + self.square_length/10,
        position[0] * self.square_length + self.square_length/10,
        (position[1] + 1) * self.square_length - self.square_length/10,
        (position[0] + 1) * self.square_length - self.square_length/10, fill = "white")


    def square_coordinate_calculator(self, row, column):
        """
        Metoden ansvarar för att beräkna koordinaterna för varje start och endpunkt för varje kvadrat, DVS:
        väggarna, gångerna och lösarna
        inparameter: row, column (int, int)
        return: x_coords, end_x_coords, y_coords, end_y_coords (float, float, float, float)
        """

        x_coords = column * self.square_length
        y_coords = row * self.square_length
        end_x_coords = (column + 1) * self.square_length
        end_y_coords = (row + 1) * self.square_length

        return x_coords, end_x_coords, y_coords, end_y_coords
        

    def move_solver_marker(self, position): 
        """
        Metoden ansvarar för att ändra positionen för markören
        inparameter: position (tupel)
        return: None
        """
        
        row, column = position
        x_coords, end_x_coords, y_coords, end_y_coords = self.square_coordinate_calculator(row, column)
        self.canvas.coords(self.box, x_coords + self.square_length/10, y_coords + self.square_length/10,
        end_x_coords - self.square_length/10, end_y_coords - self.square_length/10)



    def maze_grid(self, maze):
        """
        Metoden ansvarar för att illustrera, start, mål, vägg och gång för varje labyrint
        inparameter: maze (matris)
        return: None
        """

        for row in range(len(maze)):
            for column in range(len(maze[row])):
                x_coords, end_x_coords, y_coords, end_y_coords = self.square_coordinate_calculator(row, column)

                if maze[row][column] == 0:
                    self.canvas.create_rectangle(x_coords, y_coords, end_x_coords, end_y_coords, fill = "black")
                else:
                    self.canvas.create_rectangle(x_coords, y_coords, end_x_coords, end_y_coords, fill = "green")


        x_coords, end_x_coords, y_coords, end_y_coords = self.square_coordinate_calculator(0, 1) 
        self.canvas.create_rectangle(x_coords, y_coords, end_x_coords, end_y_coords, fill = "red") #Start ruta
        
        x_coords, end_x_coords, y_coords, end_y_coords = (
        self.square_coordinate_calculator(len(maze) - 1, len(maze[-1]) - 2))
        self.canvas.create_rectangle(x_coords, y_coords, end_x_coords, end_y_coords, fill = "blue") #Mål ruta

        
class Maze_window:
    """
    Klassen Maze_window ansvarar för att skapa fönstret
    där varje frame-objekt och knappen "starta om med ny labyrint" ska ingå
    """

    def __init__(self, position, direction, maze, step_count, GOAL, new_maze_function):
        """
        Konstruktorn ansvarar för att ge nödvändiga inparametrar för objektet, huvudfönster.
        inparameter: position, direction, maze, step_count, GOAL, new_maze_function 
        (tupel, tupel, matris, int, tupel, lambda funktion)
        return: None
        """

        self.create_main_window()

        self.new_maze_function = new_maze_function

        self.generate_maze_frames(position, maze)
        self.generate_maze_button(lambda: self.buttonpress(position, direction, step_count, GOAL))
        
        self.main_window.protocol("WM_DELETE_WINDOW", self.closed_main_window)   



    def create_main_window(self):
        """
        Metoden ansvarar för att skapa/initiera huvudfönstret
        inparameter: None
        return: None
        """

        self.main_window = Tk()
        self.main_window.geometry(WINDOW_SIZE)
        self.main_window.config(bg = "black")



    def generate_maze_frames(self, position, maze):
        """
        Metoden ansvarar för att skapa objekt ur Maze_frame - klassen
        inparameter: position, maze (tupel, matris)
        return: None
        """
        
        left_maze = Maze_frame(position, maze, "LEFT:", 0)
        left_maze.grid(row = 0, column = 0)

        right_maze = Maze_frame(position, maze, "RIGHT:", 0)
        right_maze.grid(row = 0, column = 1)

        self.maze_frame = (left_maze, right_maze)



    def generate_maze_button(self, buttonpress):
        """
        Metoden ansvarar för att skapa knappobjektet ur klassen Button, som används för att generera en ny labyrint
        inparameter: buttonpress (metod som anropas för knappen)
        return: None
        """

        self.create_new_maze_button = Button(text = "Create new maze", font = 24,
        command = buttonpress, state = "disabled")
        
        self.create_new_maze_button.grid(row=1, columnspan=2)



    def buttonpress(self, position, direction, step_count, GOAL):
        """
        Metoden ansvarar för kommandot/sekvensen som ska initieras vid nedtryck av given knapp
        inparameter: position, direction, step_count, GOAL (tupel, tupel, int, tupel)
        return: None
        """

        self.new_maze = self.new_maze_function()
        self.restart_maze(position, step_count)
        self.restart_solvers(position, direction, step_count)
        self.maze_frame[0].after_id = self.maze_frame[0].after(UPDATE_SPEED, graphic_update, self.maze_frame,
        self.solvers, GOAL, self.create_new_maze_button)



    def closed_main_window(self):
        """
        Metoden ansvarar för stoppning av det grafiska användargränssnittet när fönstret stängs ned
        inparameter: None
        return: None
        """

        for frame in self.maze_frame:
            frame.after_cancel(frame.after_id)

        self.main_window.destroy()



    def restart_maze(self, position, step_count):
        """
        Metoden ansvarar för att återställa markören och stegräknaren, samt att tömma canvas för objekten med Maze_frame-klassen
        inparameter: position, step_count (tupel, int)
        return: None
        """

        self.create_new_maze_button.config(state = "disabled")

        for frame in self.maze_frame:

            frame.canvas.delete("all")
            frame.maze_grid(self.new_maze)
            frame.create_solver_marker()
            frame.step_counter(step_count)
            frame.move_solver_marker(position)


    def restart_solvers(self, position, direction, step_count):
        """
        Metoden ansvarar för att starta om varje objekt/lösare från klassen Maze_solver,
        i modulen "alghorithm.py".
        inparameter: position, direction, step_count (tupel, tupel, int)
        return: None
        """
        self.solvers = create_solvers(position, self.new_maze, direction, step_count)
            



def graphic_update(maze_frame, solvers, GOAL, create_new_maze_button):
    """
    Funktionen ansvarar för varje uppdaterad vy/rörelse för varje gång en lösare tar ett steg
    inparameter: maze_frame, solvers, GOAL, create_new_maze_button (tupel, tupel, tupel, objekt från klassen Button)
    return: None
    """

    for maze_view, solver in zip(maze_frame, solvers):      #zip - https://docs.python.org/3.3/library/functions.html
        if solver.position != GOAL:
            direction = solver.movement_direction()
            solver.one_move(direction)
            maze_view.move_solver_marker(solver.position)
            maze_view.step_counter(solver.step_count)

    if (solvers[0].position != GOAL) or (solvers[1].position != GOAL):
        maze_view.after_id = maze_view.after(UPDATE_SPEED, graphic_update, maze_frame, solvers, GOAL, create_new_maze_button)

    else:
        
        create_new_maze_button.config(state = "normal")