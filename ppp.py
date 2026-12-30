import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

n = int(input("How many objects you want to add? : "))

class body:

    def __init__(self, m, x, xs, y, ys, vx, vy, ball, traj):
        
        self.m = m
        self.x = x
        self.xs = xs
        self.y = y
        self.ys = y
        self.axx = self.ay = 0
        self.vx = vx
        self.vy = vy
        self.ball = ball
        self.traj = traj

G = 39.4769

dt = 1e-5
t = 0

fig, ax = plt.subplots()

objects = []
    
for i in range(n):

    f = i + 1
    m = float(input(f"Input mass of {f} object (in solar mass):"))
    x = float(input(f"x of obj {f}: "))
    y = float(input(f"y of obj {f}: "))
    xs = []
    ys = []
    xs.append(x)
    ys.append(y)

    speed = float(input(f"Initial speed of obj {f}: "))
    angle = math.radians(int(input(f"Angle of movement of obj {f}:")))

    vx = speed * math.cos(angle)
    vy = speed * math.sin(angle)

    size = 4 + 3*math.log10(1 + m*1e6)

    ball, = ax.plot([], [], "o", markersize=size)
    traj, = plt.plot([], [], "r", markersize=2)
    
    obj = body(m, x, xs, y, ys, vx, vy, ball, traj)
    objects.append(obj)


stradaniebolimuchenia = 1.5 * max(max(abs(b.x), abs(b.y)) for b in objects)
ax.set_xlim(-stradaniebolimuchenia, stradaniebolimuchenia)
ax.set_ylim(-stradaniebolimuchenia, stradaniebolimuchenia)
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)


def update(frame):

    global t

    for ertwetr in range(550):

        for b in objects:
            b.axx = b.ay = 0.0
        
        for j in range(len(objects)):
            for g in range(j+1, len(objects)):

                a, b, = objects[j], objects[g]
                dx, dy = b.x - a.x, b.y - a.y

                r = math.hypot(dx, dy)

                if r <= 0.01:
                    print(f"Time (simulation): {t:.5f} yr")
                    anim.event_source.stop()
                    return [bd.ball for bd in objects]


                a.axx +=  G *b.m * dx / r**3
                a.ay +=  G * b.m * dy / r**3
                b.axx -= G * a.m * dx / r**3
                b.ay -= G * a.m * dy / r**3
             
        for j in objects:
            j.vx += j.axx * dt
            j.vy += j.ay * dt
            j.x += j.vx * dt
            j.y += j.vy * dt

        t += dt

        for o in objects:
            o.ball.set_data([o.x], [o.y])
            o.traj.set_data([o.x], [o.y])
    return [o.traj for o in objects]

anim = FuncAnimation(fig, update, interval=20, blit=False, cache_frame_data = False)
plt.show()


