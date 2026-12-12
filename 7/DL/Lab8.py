import numpy as np


class Gridworld:
    def __init__(self, size=5):
        self.size = size
        self.grid = np.zeros((size, size))
        self.start = (0, 0)
        self.goal = (size - 1, size - 1)
        self.obstacles = [(1, 1), (2, 2), (3, 1)]
        self.agent_pos = self.start
        self.result()

    def result(self):
        self.grid = np.zeros((self.size, self.size))
        self.grid[self.goal] = 2
        for obs in self.obstacles:
            self.grid[obs] = -1
        self.agent_pos = self.start

    def step(self, action):
        moves = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
        move = moves.get(action, (0, 0))
        new_pos = (self.agent_pos[0] + move[0], self.agent_pos[1] + move[1])
        if (
            0 <= new_pos[0] < self.size
            and 0 <= new_pos[1] < self.size
            and new_pos not in self.obstacles
        ):
            self.agent_pos = new_pos
            done = self.agent_pos == self.goal
            return self.agent_pos, done
        return self.agent_pos, False

    def display(self):
        display_grid = np.copy(self.grid)
        display_grid[self.agent_pos] = 1
        print(display_grid,"\n")


env = Gridworld()
env.display()
state, done = env.step("right")
env.display()
