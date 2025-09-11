import random
import os

def dead_state(height, width):
    board = []
    for i in range(height):
        row = []
        for j in range(width):
            row.append(0)
        board.append(row)
    return board

width = 5
height = 5


def random_state(height, width):
    state = dead_state(height, width)
    
    for i in range(height):
        for j in range(width):
            random_number = random.random()
            if random_number >= 0.5:
                state[i][j] = 1
            else:
                state[i][j] = 0
    
    return state

def count_neighbors(board, row, col):
    """Count the number of live neighbors around a cell at (row, col)"""
    count = 0
    height = len(board)
    width = len(board[0])
    
    # Check all 8 neighboring cells
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0:  # Skip the cell itself
                continue
            
            # Calculate neighbor position with wraparound
            neighbor_row = (row + i) % height
            neighbor_col = (col + j) % width
            
            if board[neighbor_row][neighbor_col] == 1:
                count += 1
    
    return count

def next_board_state(initial_state):
    """Calculate the next board state according to Conway's Game of Life rules"""
    height = len(initial_state)
    width = len(initial_state[0])
    
    # Create a new board for the next state
    next_state = []
    for i in range(height):
        row = []
        for j in range(width):
            row.append(0)
        next_state.append(row)
    
    # Apply Conway's rules to each cell
    for i in range(height):
        for j in range(width):
            neighbors = count_neighbors(initial_state, i, j)
            current_cell = initial_state[i][j]
            
            if current_cell == 1:  # Live cell
                if neighbors < 2:  # Underpopulation
                    next_state[i][j] = 0
                elif neighbors == 2 or neighbors == 3:  # Survival
                    next_state[i][j] = 1
                else:  # Overpopulation (neighbors > 3)
                    next_state[i][j] = 0
            else:  # Dead cell
                if neighbors == 3:  # Reproduction
                    next_state[i][j] = 1
                else:
                    next_state[i][j] = 0
    
    return next_state

def render(state):
    for i in range(len(state)):
        for j in range(len(state[i])):
            print(state[i][j], end=" ")
        print()

# Test the functions
terminal_width = os.get_terminal_size().columns
terminal_height = os.get_terminal_size().lines

# Use terminal dimensions for the board
board_width = terminal_width // 2  # Divide by 2 since we print each cell with a space
board_height = terminal_height - 2  # Leave some space for prompt

print(f"Board size: {board_height} x {board_width}")
print()

# a_dead_state = dead_state(board_height, board_width)
# render(a_dead_state)

print()
a_random_state = random_state(board_height, board_width)

# Run the game forever
import time
generation = 0
current_state = a_random_state

while True:
    # Clear screen (works on most terminals)
    print("\033[2J\033[H", end="")
    
    print(f"Generation {generation}")
    print(f"Board size: {board_height} x {board_width}")
    print()
    
    render(current_state)
    
    # Calculate next generation
    current_state = next_board_state(current_state)
    generation += 1
    
    # Small delay to make it watchable
    time.sleep(0.1)