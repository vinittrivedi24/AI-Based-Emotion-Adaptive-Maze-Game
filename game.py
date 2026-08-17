import pygame
from maze_generator import MazeGenerator


class MazeGame:

    def __init__(self, difficulty, emotion):

        pygame.init()

        self.difficulty = difficulty
        self.emotion = emotion

        # Maze sizes
        self.sizes = {
            1: 15,
            2: 19,
            3: 23,
            4: 27,
            5: 31
        }

        self.maze_size = self.sizes.get(
            difficulty,
            23
        )

        # Tile size
        self.tile_size = 25

        # Top information area
        self.info_height = 100

        # Screen size
        self.width = (
            self.maze_size *
            self.tile_size
        )

        self.height = (
            self.maze_size *
            self.tile_size
            + self.info_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "Emotion Adaptive Maze"
        )

        # Fonts
        self.title_font = pygame.font.SysFont(
            "Arial",
            24,
            bold=True
        )

        self.info_font = pygame.font.SysFont(
            "Arial",
            18
        )

        self.small_font = pygame.font.SysFont(
            "Arial",
            15
        )

        # Generate maze
        generator = MazeGenerator(
            self.maze_size
        )

        self.maze = generator.generate()

        # Player
        self.player_x = 1
        self.player_y = 1

        # Finish
        self.end_x = self.maze_size - 2
        self.end_y = self.maze_size - 2

        self.clock = pygame.time.Clock()

        self.running = True
        self.completed = False

        # Colors
        self.background = (
            25,
            25,
            25
        )

        self.wall_color = (
            40,
            40,
            40
        )

        self.path_color = (
            220,
            220,
            220
        )

        self.player_color = (
            50,
            150,
            255
        )

        self.end_color = (
            50,
            220,
            80
        )

    def set_emotion(self, emotion):

        self.emotion = emotion

    def is_valid_move(self, x, y):

        if x < 0 or x >= self.maze_size:
            return False

        if y < 0 or y >= self.maze_size:
            return False

        return self.maze[y][x] == 0

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                self.running = False

                return "quit"

            if event.type == pygame.KEYDOWN:

                new_x = self.player_x
                new_y = self.player_y

                if event.key in (
                    pygame.K_LEFT,
                    pygame.K_a
                ):
                    new_x -= 1

                elif event.key in (
                    pygame.K_RIGHT,
                    pygame.K_d
                ):
                    new_x += 1

                elif event.key in (
                    pygame.K_UP,
                    pygame.K_w
                ):
                    new_y -= 1

                elif event.key in (
                    pygame.K_DOWN,
                    pygame.K_s
                ):
                    new_y += 1

                if self.is_valid_move(
                    new_x,
                    new_y
                ):

                    self.player_x = new_x
                    self.player_y = new_y

        # Check finish
        if (
            self.player_x == self.end_x
            and
            self.player_y == self.end_y
        ):

            self.completed = True

        return None

    def draw(self):

        self.screen.fill(
            self.background
        )

        # Header
        pygame.draw.rect(
            self.screen,
            (
                15,
                15,
                15
            ),
            (
                0,
                0,
                self.width,
                self.info_height
            )
        )

        # Title
        title = self.title_font.render(
            "EMOTION ADAPTIVE MAZE",
            True,
            (255, 255, 255)
        )

        self.screen.blit(
            title,
            (15, 8)
        )

        # Emotion
        emotion_text = self.info_font.render(
            "Emotion: " +
            self.emotion.upper(),
            True,
            (255, 255, 255)
        )

        self.screen.blit(
            emotion_text,
            (15, 40)
        )

        # Difficulty
        difficulty_text = self.info_font.render(
            "Difficulty: " +
            str(self.difficulty),
            True,
            (255, 255, 255)
        )

        self.screen.blit(
            difficulty_text,
            (200, 40)
        )

        # Controls
        controls = self.small_font.render(
            "Move: WASD / Arrow Keys",
            True,
            (180, 180, 180)
        )

        self.screen.blit(
            controls,
            (15, 68)
        )

        # Draw maze
        for y in range(
            self.maze_size
        ):

            for x in range(
                self.maze_size
            ):

                screen_x = (
                    x * self.tile_size
                )

                screen_y = (
                    y * self.tile_size
                    + self.info_height
                )

                if self.maze[y][x] == 1:

                    pygame.draw.rect(
                        self.screen,
                        self.wall_color,
                        (
                            screen_x,
                            screen_y,
                            self.tile_size,
                            self.tile_size
                        )
                    )

                else:

                    pygame.draw.rect(
                        self.screen,
                        self.path_color,
                        (
                            screen_x,
                            screen_y,
                            self.tile_size,
                            self.tile_size
                        )
                    )

        # Draw finish
        pygame.draw.rect(
            self.screen,
            self.end_color,
            (
                self.end_x * self.tile_size,
                self.end_y * self.tile_size
                + self.info_height,
                self.tile_size,
                self.tile_size
            )
        )

        # Draw player
        pygame.draw.circle(
            self.screen,
            self.player_color,
            (
                self.player_x * self.tile_size
                + self.tile_size // 2,

                self.player_y * self.tile_size
                + self.info_height
                + self.tile_size // 2
            ),
            self.tile_size // 3
        )

        # Completed message
        if self.completed:

            overlay = pygame.Surface(
                (
                    self.width,
                    self.height
                )
            )

            overlay.set_alpha(210)
            overlay.fill(
                (0, 0, 0)
            )

            self.screen.blit(
                overlay,
                (0, 0)
            )

            win_text = self.title_font.render(
                "MAZE COMPLETED!",
                True,
                (255, 255, 255)
            )

            text_rect = win_text.get_rect(
                center=(
                    self.width // 2,
                    self.height // 2
                )
            )

            self.screen.blit(
                win_text,
                text_rect
            )

            continue_text = self.small_font.render(
                "Press R to generate a new maze",
                True,
                (200, 200, 200)
            )

            continue_rect = continue_text.get_rect(
                center=(
                    self.width // 2,
                    self.height // 2 + 40
                )
            )

            self.screen.blit(
                continue_text,
                continue_rect
            )

        pygame.display.flip()

    def update(self):

        result = self.handle_events()

        if result == "quit":
            return "quit"

        if self.completed:

            keys = pygame.key.get_pressed()

            if keys[pygame.K_r]:

                self.reset()

        self.draw()

        self.clock.tick(60)

        return "running"

    def reset(self):

        generator = MazeGenerator(
            self.maze_size
        )

        self.maze = generator.generate()

        self.player_x = 1
        self.player_y = 1

        self.completed = False