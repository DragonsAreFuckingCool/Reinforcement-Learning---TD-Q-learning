import numpy as np
import matplotlib.pyplot as plt

class GridWorld:
    def __init__(self, size=4, goal=(3, 3)):
        self.size = size
        self.goal = goal
        self.reset()

    def reset(self):
        self.agent_pos = [0, 0]
        return self._get_state()

    def _get_state(self):
        return self.agent_pos[0] * self.size + self.agent_pos[1]

    def step(self, action):
        # Actions: 0 = up, 1 = right, 2 = down, 3 = left
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        new_pos = [
            self.agent_pos[0] + moves[action][0],
            self.agent_pos[1] + moves[action][1]
        ]

        # Stay in bounds
        if 0 <= new_pos[0] < self.size and 0 <= new_pos[1] < self.size:
            self.agent_pos = new_pos

        done = (tuple(self.agent_pos) == self.goal)
        reward = 1 if done else 0

        return self._get_state(), reward, done


