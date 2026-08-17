import random

class MazeGenerator:

    def __init__(self, size):

        self.size = size

        # Make sure size is odd
        if self.size % 2 == 0:
            self.size += 1

        self.maze = [
            [1 for _ in range(self.size)]
            for _ in range(self.size)
        ]

    def generate(self):

        # Start position
        start_x = 1
        start_y = 1

        self.maze[start_y][start_x] = 0

        self.carve(
            start_x,
            start_y
        )

        # Start
        self.maze[1][1] = 0

        # Finish
        self.maze[
            self.size - 2
        ][
            self.size - 2
        ] = 0

        return self.maze

    def carve(self, x, y):

        directions = [
            (2, 0),
            (-2, 0),
            (0, 2),
            (0, -2)
        ]

        random.shuffle(directions)

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if (
                nx > 0
                and nx < self.size - 1
                and ny > 0
                and ny < self.size - 1
                and self.maze[ny][nx] == 1
            ):

                # Remove wall between cells
                self.maze[
                    y + dy // 2
                ][
                    x + dx // 2
                ] = 0

                self.maze[ny][nx] = 0

                self.carve(
                    nx,
                    ny
                )