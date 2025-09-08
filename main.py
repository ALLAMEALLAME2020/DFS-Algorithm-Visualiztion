import pygame
import json
import threading
import time
import os
import sys
import colorama
from colorama import Fore, Style, init
init(autoreset=True)
pygame.init()
pygame.display.set_caption("Hello, World")

background_color = (27, 26, 23) 
walls_color = (230, 213, 184)
start_cell_color = (69, 204, 16)
end_cell_color = (209, 81, 62)
BFS_cells_color = (35, 19, 110)
BFS_Short_path_color = (255, 251, 23)
BFS_Dead_cells = (255, 172, 5)
lines_color = (50, 50, 50)

screen_x, screen_y = 600, 600
screen = pygame.display.set_mode((screen_x, screen_y))
screen.fill(background_color)
clock = pygame.time.Clock()
cell_size = 10



Testing_maze = False    # Make it True if you want to use the deafault Maze List ------------------


walls_list = []
start_cell_codinates = []
end_cell_codinates = []


running = True
start_cell_valid = True
end_cell_valid = True


if Testing_maze:
    if os.path.exists('MazeList.txt') == False:
        if os.name == 'nt':
            os.system('cls')
        else:     
            os.system('clear')
        print(f"{Style.BRIGHT}{Fore.RED}[ERROR] - NoneExistent 'MazeList.txt' file. Make sure to create the file and past the maze list or, Reset the {Fore.CYAN}'Testing_maze'{Fore.RED} to false.")
        sys.exit()

    with open('MazeList.txt', 'r+') as ReadMaze:
        walls_list = json.load(ReadMaze)
        
    def Draw_BFS_cells(POS): # Use the walls data from 'MazeLists.txt' to generat the walls
        pygame.draw.rect(screen, walls_color, (((POS[0] * cell_size) - cell_size, (POS[1] * cell_size) - cell_size), (cell_size, cell_size)))
    for index in walls_list:
        Draw_BFS_cells(index)





def clear():
    if os.name == 'nt':
        os.system('cls')
    else:     
        os.system('clear')

clear()
print(f"""{Style.BRIGHT} {Fore.MAGENTA}
Hey. Im TOM,
      {Fore.GREEN}(Q){Fore.MAGENTA} Key in keyboard  : Close the Pygame window.
      {Fore.GREEN}(C){Fore.MAGENTA} Key in keyboard  : Clear all the celles from Pygame window.
      {Fore.GREEN}(S){Fore.MAGENTA} Key in keyboard  : Start The BFS Algorithm.
      {Fore.GREEN}(D){Fore.MAGENTA} Key in keyboard  : Cancle the Algorithm.
Tips :
    [<-] {Fore.GREEN}Left Clicks{Fore.MAGENTA} In your mouse  : Builde (add) Cells.
    [->] {Fore.GREEN}Right Clicks{Fore.MAGENTA} In your mouse  : Remouve (Delete) Cells.

    Note :
        {Fore.CYAN}First two right clicks in your mouse well used as {Fore.GREEN}'Start' {Fore.CYAN}And {Fore.RED}'End' {Fore.CYAN}cells.
        {Fore.CYAN}You can change the map size from the line {Fore.GREEN}'22'{Fore.CYAN}. In the code. 

""")







def Painting(cell_x, cell_y):
    POS = [cell_x, cell_y]
    global start_cell_codinates, start_cell_valid, end_cell_codinates, end_cell_valid  # Make the changes in the outside varibles
    if start_cell_valid == True: # Making sure that the start point well be used one time only
        start_cell_codinates = [cell_x, cell_y]
        pygame.draw.rect(screen, start_cell_color, ((cell_x * cell_size) - (cell_size), (cell_y * cell_size) - (cell_size), cell_size, cell_size))
        start_cell_valid = False
        pygame.display.update()

    elif end_cell_valid == True: # Making sure that the End point well be used one time only
        end_cell_codinates = [cell_x, cell_y]
        pygame.draw.rect(screen, end_cell_color, ((cell_x * cell_size) - (cell_size), (cell_y * cell_size) - (cell_size), cell_size, cell_size))
        end_cell_valid = False
        pygame.display.update()
    
    else:
        POS = [cell_x, cell_y]
        if POS == start_cell_codinates:
            start_cell_valid = True
            start_cell_codinates = []
        elif POS == end_cell_codinates:
            end_cell_valid = True
            end_cell_codinates = []
        pygame.draw.rect(screen, walls_color, ((cell_x * cell_size) - (cell_size), (cell_y * cell_size) - (cell_size), cell_size, cell_size))
        pygame.display.update()
    pass


def Deleting(cell_x, cell_y):
    global start_cell_codinates, start_cell_valid, end_cell_codinates, end_cell_valid  # Make the changes in the outside varibles
    if [cell_x, cell_y] == start_cell_codinates:
        start_cell_codinates = [] # Rest The Cell Validiation
        start_cell_valid = True
        pygame.display.update()

    if [cell_x, cell_y] == end_cell_codinates:
        end_cell_codinates = [] # Rest The Cell Validiation
        end_cell_valid = True
        pygame.display.update()
    
    if [cell_x, cell_y] in walls_list:
        walls_list.remove([cell_x, cell_y]) # Rest the Selected Wall Cell
        drawing = threading.Thread(target=Deleting, args=(cell_x, cell_y))
        drawing.start()
        pygame.display.update()

    # Walls deleting
    pygame.draw.rect(screen, background_color, ((cell_x * cell_size) - (cell_size), (cell_y * cell_size) - (cell_size), cell_size, cell_size))
    pass


def ClearTheMap(): # Rest All the Vribles to Default & Vlidiation of start and end cells
    global walls_list, start_cell_codinates, end_cell_codinates, start_cell_valid, end_cell_valid
    walls_list = []
    start_cell_codinates = []
    end_cell_codinates = []

    start_cell_valid = True
    end_cell_valid = True

    screen.fill(background_color) # Clear the map
    pass



def BFS():
    TimeStart = time.time()
    visited = set()
    Vallid_Cells = set()
    query = []

    # Short Path Varibles
    Path = []
    Parents = {}
    EndPoint = tuple(end_cell_codinates)


    query.append(start_cell_codinates)


    def Draw_BFS_cells(POS): # Draw the New BFS cell Path
        if tuple(POS) not in visited:
            Vallid_Cells.add(tuple(POS))
        pygame.draw.rect(screen, BFS_cells_color, (((POS[0] * cell_size) - cell_size, (POS[1] * cell_size) - cell_size), (cell_size, cell_size)))

    def Draw_BFS_Dead_cell(POS): # If the BFS cell have > 3 neighbors are walls. the cell well be defined as dead cell
        pygame.draw.rect(screen, BFS_Dead_cells, (((POS[0] * cell_size) - cell_size, (POS[1] * cell_size) - cell_size), (cell_size, cell_size)))
        pass



    def BFS_Short_Path(POS, index):
        POS = list(POS)
        if POS == start_cell_codinates or POS == end_cell_codinates: # Filttring The 'End' and 'Start' points
            return
        

        Line_StartPoint = (Path[index-1][0] * cell_size) - (cell_size // 2), (Path[index-1][1] * cell_size) - (cell_size // 2)
        Line_EndPoint = (Path[index+1][0] * cell_size) - (cell_size // 2), (Path[index+1][1] * cell_size) - (cell_size // 2)
            
        
        pygame.draw.line(screen, BFS_Short_path_color, 
            Line_StartPoint, # Start Point (X, Y)
            Line_EndPoint, # End Point (X, Y)
            width=3
        )
        pass
    


    def filltering(POS): # Fillter if the cell is wall or End point or a valid path
        if POS in walls_list or tuple(POS) in visited or POS[0] > (screen_x // cell_size) or POS[0] <= 0  or POS[1] > (screen_y // cell_size) or POS[1] <= 0:
            visited.add(tuple(POS))
            return False
        return True
        




    while query:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d:
                    print(f'{Style.BRIGHT}{Fore.CYAN}[K] Pressed (D)')
                    query = []
                    Vallid_Cells = []
                    return

        current = query.pop(0)

        if filltering(current) == True: # Get The Cell status from filltring function
 
            visited.add(tuple(current)) # Mark the current cell as visited cell



            neighbors  = [
                    [current[0] + 1, current[1]], # Right Cell
                    [current[0] - 1, current[1]], # Left cell
                    [current[0], current[1] + 1], # Down cell
                    [current[0], current[1] - 1],  # Up cell
                ]



            
            DeadCell_Condition = 0 # Must to be >= 3. to defiend the cell as dead cell
            for index in neighbors:
                if index in walls_list or (index[0] <= 0 or index[0] >= screen_x) or (index[1] <= 0 or index[1] >= screen_y):
                    DeadCell_Condition += 1
                if DeadCell_Condition >= 3:
                    DeadCell_Condition = 0
                    if current == start_cell_codinates or current == end_cell_codinates:
                        continue
                    Draw_BFS_Dead_cell(current)


                if filltering(index):
                    # Geting the short path
                    Parents[tuple(index)] = tuple(current)

                    if index == end_cell_codinates:
                        clear()
                        

                        while EndPoint in Parents: # Revese searching for the shorts path
                            Path.append(EndPoint)
                            EndPoint = Parents[EndPoint] # Get the parent of every cell


                        Path.append(start_cell_codinates)
                        Path.reverse() # Reverse the Path to start from the 'GREEN' to 'RED' point
                        for index, Build_Short_Path in enumerate(Path): # Start BUild the path
                            BFS_Short_Path(Build_Short_Path, index)

                        Time_Taken = time.time() - TimeStart
                        print(f"""{Style.BRIGHT}{Fore.MAGENTA}
------------------------------| Solving End .
    Start Cell POS : {Fore.GREEN} {start_cell_codinates}{Fore.MAGENTA}.
    End Cell POS   : {Fore.GREEN} {current}{Fore.MAGENTA}.
    Time Taken     : {Fore.GREEN} {Time_Taken:.3f}s{Fore.MAGENTA}
    Checked Cells  : {Fore.GREEN} {len(visited)}{Fore.MAGENTA}.
    Vallid Cells   : {Fore.GREEN} {len(Vallid_Cells)}{Fore.MAGENTA}.
    Path Longer    : {Fore.GREEN} {len(Path)}{Fore.MAGENTA}.
------------------------------|
                        {Style.RESET_ALL}""")


                        query = []
                        Vallid_Cells = []
                        return True
                    query.append(index)
                    Draw_BFS_cells(index)
                    pygame.display.update()
                    # time.sleep(0.01) # Deliate
                

                
    return False



def CheckTheMap(): # Check If Ther is a start and end cells in the map
    if start_cell_valid == True or end_cell_valid == True:
        return print(f"{Fore.MAGENTA}{Style.BRIGHT}Cannont Start the Algorithm. Make sure to sellect a valid cells {Fore.GREEN}'Start' {Fore.MAGENTA}& {Fore.RED}'End'")
    else:
        if BFS() == True:
            return print(f'{Style.BRIGHT}{Fore.GREEN} Maze have been solved. !!')
        else:
            return print(f'{Style.BRIGHT}{Fore.RED} In Exepted error was happened... Cannont solve the maze (Try To reste). !!')




while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0 # Stop Running after closing the tab
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                print(f'{Style.BRIGHT}{Fore.CYAN}[K] Pressed (Q)')
                running = 0 # close the game after pressing Q
            elif event.key == pygame.K_c:
                print(f'{Style.BRIGHT}{Fore.CYAN}[K] Pressed (C)')
                ClearTheMap()
            elif event.key == pygame.K_s:
                print(f'{Style.BRIGHT}{Fore.CYAN}[K] Pressed (S)')  # Check If Ther is a start and end cells in the map
                CheckTheMap()
                
            elif event.key == pygame.K_g:
                print(f'\n\nStart Cell  : {start_cell_valid}\n End Cell  : {end_cell_valid}\n\n')

        mouse_btn = pygame.mouse.get_pressed()
        if mouse_btn[0]: # Add building (Hold Left Click)
            cell_x = int((event.pos[0] + cell_size) / cell_size)
            cell_y = int((event.pos[1] + cell_size) / cell_size)
            if [cell_x, cell_y] not in walls_list:
                if start_cell_valid == False and end_cell_valid == False: # Making sure that the start and end cells are not saving in the list
                    walls_list.append([cell_x, cell_y]) # save the wall cell in list
                
            Painting(cell_x, cell_y)


        if mouse_btn[2]: # Delete building (Hold Right Click)
            cell_x = int((event.pos[0] + cell_size) / cell_size)
            cell_y = int((event.pos[1] + cell_size) / cell_size)
            Deleting(cell_x, cell_y)



    for x in range(0, screen_x, cell_size): # Draw Col lines
        pygame.draw.line(screen, lines_color, (x, 0), (x, 600))
    
    for y in range(0, screen_y, cell_size): # Draw Row lines
        pygame.draw.line(screen, lines_color, (0, y), (600, y))


    pygame.display.update()
    clock.tick(60)


pygame.quit()
