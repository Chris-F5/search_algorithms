import numpy as np
import PIL.Image

class Map:
    def __init__(self, size=(50,50), goal=(49,49)):
        self.grid = np.zeros(size, dtype=np.bool)
        self.goal = goal
        self.search_list = []

    def neighbours(self, state):
        self.search_list.append(state)
        neighbours = []
        for x in range(state[0]-1, state[0]+2):
            for y in range(state[1]-1, state[1]+2):
                if x == state[0] and y == state[1]:
                    continue
                if x < 0 or x >= self.grid.shape[1]:
                    continue
                if y < 0 or y >= self.grid.shape[0]:
                    continue
                if self.grid[y][x] == False:
                    d = np.linalg.norm((y-state[0], y-state[1]))
                    neighbours.append(((x, y), d))
        neighbours.reverse()
        return neighbours
    def is_goal(self, state):
        return state[0] == self.goal[0] and state[1] == self.goal[1]

    def walls(self):
        walls = []
        for x in range(self.grid.shape[1]):
            for y in range(self.grid.shape[0]):
                if self.grid[y][x]:
                    walls.append((x,y))
        return walls

    def heuristic(self, state):
        d = (self.goal[0]-state[0], self.goal[1]-state[1])
        return np.linalg.norm(d)

#    def draw_animation(self, fname):
#        visited = set()
#        for i,state in enumerate(self.search_list):
#            visited.add(state)
#            img = self.draw_states(visited)
#            img.save(f"tmp/{i:04d}-{fname}")
#
#    def draw_states(self, states):
#        img_np = 255 - (self.grid * 255)
#        img_np = np.repeat(img_np[:,:,np.newaxis], 3, axis=2)
#        for state in states:
#            img_np[state[1]][state[0]] = [255, 0.0, 0.0]
#        img = PIL.Image.fromarray(np.astype(img_np, np.uint8))
#        return img


def rand_map(map, count):
    x = np.random.randint(0, map.grid.shape[1], count)
    y = np.random.randint(0, map.grid.shape[0], count)
    for i in range(count):
        map.grid[y[i]][x[i]] = True

#map = Map()
#rand_map(map, 1000)
#path = bfs(map, (0,0))
#print(path)
#map.draw_animation("anim.png")
