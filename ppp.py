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
        self.ys = ys
        self.axx = self.ay = 0
        self.vx = vx
        self.vy = vy
        self.ball = ball
        self.traj = traj

G = 39.4769

ddt = 0.005
t = 0
dt = 1e-5

fig, ax = plt.subplots()

objects = []

for i in range(n):

    f = i + 1
    m = float(input(f"Input mass of {f} object (in solar mass):"))
    x = float(input(f"x of obj {f}: "))
    y = float(input(f"y of obj {f}: "))
    xs = []
    ys = []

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
hit = False
 
def predict(objects, dt, hit):
    for step in range(50): #i was editing this part on mobile code editor, and due to phone unableness to compute all trajectory of moving, i cutted it to a half. if you want whole trajectory, change number in range(50) to a higher number.
        if hit == True:
            break
        for ertwetre in range(550):
            if hit == True:
                break
            for j in objects:
                j.axx = j.ay = 0.0
            for j in range(len(objects)):
                if hit == True:
                    break
                for g in range(j + 1, len(objects)):
                    a, b = objects[j], objects[g]
                    dx, dy = b.x - a.x, b.y - a.y

                    r = math.hypot(dx, dy)

                    if r <= 0.01:
                        hit = True
                        break

                    a.axx += G * b.m * dx / r**3
                    a.ay += G * b.m * dy / r**3
                    b.axx -= G * a.m * dx / r**3
                    b.ay -= G * a.m * dy / r**3

            for j in objects:
                j.vx += j.axx * dt
                j.vy += j.ay * dt
                j.x += j.vx * dt
                j.y += j.vy * dt
                j.xs.append(j.x)
                j.ys.append(j.y)
            for o in objects:
                o.traj.set_data(o.xs, o.ys)
    return [o.traj for o in objects]

predict(objects, dt, hit)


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
    return [o.ball for o in objects]

out_path = "/storage/emulated/0/Download/animation.gif"
anim = FuncAnimation(fig, update, frames=120, interval=50, blit=False)
print("Saving GIF...")
anim.save(out_path, writer="pillow", fps=20) #saving gif also came from using mobile code editor due to phone lack of graphic instrument to project matplotlib. if you are using computer just change code from out_path to pring to a plt.show()
print(f"Saved: {out_path}")