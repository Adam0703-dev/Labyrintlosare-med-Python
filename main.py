"""
Adam Odeh 2026-11-16

Main ansvarar för att starta och köra programmet "The Maze Solver" som både via grafiskt användargränssnitt och terminalen
kan generera en labyrint, såväl som låta två lösare, en som följer vänster vägg, och en som följer höger vägg, lösa labyrinten
"""

import graphics
from algorithm import create_solvers
import maze_generator
import terminal_graphics
from terminal_graphics import clear_terminal

def terminal():
    """
    funktionen anvarar för att skapa användarmenyn för programmet
    inparameter: None
    return: choice (str)
    """

    print(f"""
    Welcome to the Maze solver!

    This is a program that lets two solvers solve a random maze. The first solver follows the left wall until
    it reaches to goal, whilst the second solver follows the right wall.
    
    1. Start program in terminal
    2. Generate new starting maze
    3. Open graphic view
    4. End program
    """)

    choice = input("Choose an alternative (1-4): ").strip()
    return choice


def initiate_terminal_maze(solvers, maze, GOAL):
    """
    funktionen ansvarar för att sätta igång vyn för labyrinterna med dess lösare i terminalen
    inparameter: solvers, maze, GOAL (tupel, matris, tupel)
    return: None
    """

    terminal_windows = terminal_graphics.main_terminal(maze)
    terminal_graphics.terminal_maze_update(terminal_windows, solvers, maze, GOAL)
    terminal_graphics.final_terminal_maze_update(terminal_windows, solvers, maze)
    


def initiate_random_maze_generator(maze):
    """
    funktionen ansvarar för att generera en ny labyrint för lösaren att ta sig igenom
    inparameter: maze (matris)
    return: new_maze (matris)
    """

    clear_terminal()
    miner_position = (1, 1)
    new_maze = maze_generator.create_empty_maze(maze)
    maze_generator.update_miner(new_maze, miner_position)
    return new_maze
    


def initiate_graphic_maze(position, direction, maze, solvers, step_count, GOAL):
    """
    funktionen ansvarar för att sätta igång det grafiska användargränssnittet för lösarna och labyrinten
    med möjlighet att generera nya labyrinter i vyn
    inparameter: position, direction, maze, solvers, step_count, GOAL (tupel, tupel, matris, tupel, int, tupel)
    return: None
    """

    clear_terminal()

    window = graphics.Maze_window(position, direction, maze, step_count, GOAL,
    lambda: initiate_random_maze_generator(maze))
    window.maze_frame[0].after_id = window.maze_frame[0].after(graphics.UPDATE_SPEED, graphics.graphic_update, window.maze_frame, solvers,
    GOAL, window.create_new_maze_button)   #Ett labyrintfönster väljs for att initiera uppdateringsloopen
    window.maze_frame[0].mainloop()




def main():
    """
    funktionen ansvarar för att starta programmet: The Maze Solver
    inparameter: None
    return: None
    """

    file = "maze.txt"

    try:

        maze = maze_generator.maze_reader(file)

        START = (0, 1)
        GOAL = (len(maze) - 1, len(maze[-1]) - 2) #näst sista kolumnen av bottenraden av labyrinten
        step_count = 0  
        position = START
        start_direction = (1, 0) #ned

        clear_terminal()

        while True:

            solvers = create_solvers(position, maze, start_direction, step_count)

            choice = terminal()

            if choice == "1":
                initiate_terminal_maze(solvers, maze, GOAL)

            elif choice == "2":
                maze = initiate_random_maze_generator(maze)
                print("\n    Choose option 1 or 3 to solve the new maze")


            elif choice == "3":
                initiate_graphic_maze(position, start_direction, maze, solvers, step_count, GOAL)
                

            elif choice == "4":
                clear_terminal()
                break

            else:
                print(f"\nInvalid input. Try again.")


    except FileNotFoundError:
        clear_terminal()
        print("Maze not found")



if __name__ == "__main__":
     main()
