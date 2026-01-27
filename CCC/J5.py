def harvest_value(patch, start_row, start_col):
    rows = len(patch)
    cols = len(patch[0])
    visited = [[False] * cols for _ in range(rows)]

    def is_valid_move(row, col):
        return 0 <= row < rows and 0 <= col < cols and not visited[row][col] and patch[row][col] != '*'

    def dfs(row, col):
        visited[row][col] = True
        pumpkin_value = 0

        if patch[row][col] == 'S':
            pumpkin_value += 1
        elif patch[row][col] == 'M':
            pumpkin_value += 5
        elif patch[row][col] == 'L':
            pumpkin_value += 10

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if is_valid_move(new_row, new_col):
                pumpkin_value += dfs(new_row, new_col)

        return pumpkin_value

    return dfs(start_row, start_col)

R = int(input())
C = int(input())
patch = [input() for _ in range(R)]
start_row = int(input())
start_col = int(input())

result = harvest_value(patch, start_row, start_col)
print(result)
