
matrix = []

def text_to_string(filename):
    global matrix
    with open(filename) as f:
        for line in f.readlines():
            matrix.append([c for c in line[:-1]])
            
    
text_to_string('example.txt')

def compute_total_north_north():
    total = 0
    for column_index in range(0, len(matrix[0])):
        max_value = len(matrix)
        for row_index in range(0, len(matrix)):
            cur = matrix[row_index][column_index]
            if cur == 'O':
                total += max_value
                max_value -= 1
            elif cur == '#':
                max_value = len(matrix) - row_index - 1 
        
            if cur != '.':
                print(f"found {cur} at {row_index}, {column_index}. Max value: {max_value}, total: {total}")
    return total


#print(compute_total_north_north())


def rotate(direction):
    global matrix

    # north
    if direction == 'N':
        for column_index in range(0, len(matrix[0])):
            row_value = 0
            for row_index in range(0, len(matrix)):
                cur = matrix[row_index][column_index]
                if cur == 'O':
                    matrix[row_index][column_index] = '.' 
                    matrix[row_value][column_index] = cur
                    row_value += 1
                elif cur == '#':
                    row_value = row_index + 1 

    # south
    if direction == 'S':
        for column_index in range(0, len(matrix[0])):
            row_value = len(matrix) -1 
            for row_index in range(len(matrix)-1, -1, -1):
                cur = matrix[row_index][column_index]
                if cur == 'O':
                    matrix[row_index][column_index] = '.' 
                    matrix[row_value][column_index] = cur
                    row_value += 1
                elif cur == '#':
                    row_value = row_index - 1 
    
        
    
                


def print_matrix():
    for row in matrix:
        for e in row:
            print(e, end=" ")
        print('')
    print('')
        

print_matrix()
rotate('S')
print_matrix()