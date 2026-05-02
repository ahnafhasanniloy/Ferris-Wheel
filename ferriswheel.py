from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

# ---------------- GLOBALS ----------------
angle = 0
speed = 1.0

NUM_CABINS = 8
RADIUS = 0.6

# ---------------- BASIC SHAPES ----------------
def circle(r):
    glBegin(GL_LINE_LOOP)
    for i in range(100):
        t = 2 * math.pi * i / 100
        glVertex2f(r * math.cos(t), r * math.sin(t))
    glEnd()

def filled_circle(r):
    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(0, 0)
    for i in range(100):
        t = 2 * math.pi * i / 100
        glVertex2f(r * math.cos(t), r * math.sin(t))
    glEnd()

# ---------------- GROUND (LINES ONLY) ----------------
def draw_ground():
    glColor3f(0.6, 0.6, 0.6)
    glBegin(GL_LINES)

    # horizontal line
    glVertex2f(-1, -0.6)
    glVertex2f(1, -0.6)

    # vertical grid lines
    for i in range(-10, 11):
        x = i / 10
        glVertex2f(x, -0.6)
        glVertex2f(x, -1)

    # vertical boundary lines
    glVertex2f(-1, -0.6)
    glVertex2f(-1, -1)

    glVertex2f(1, -0.6)
    glVertex2f(1, -1)

    glEnd()

# ---------------- WHEEL STRUCTURE ----------------
def draw_cabin():
    glColor3f(0.2, 0.7, 1)
    glBegin(GL_QUADS)
    glVertex2f(-0.05, -0.05)
    glVertex2f(0.05, -0.05)
    glVertex2f(0.05, 0.05)
    glVertex2f(-0.05, 0.05)
    glEnd()

def draw_wheel():
    # rim
    glColor3f(1, 1, 1)
    circle(RADIUS)

    # center hub
    glColor3f(1, 0, 0)
    filled_circle(0.04)

    # spokes
    glBegin(GL_LINES)
    for i in range(NUM_CABINS):
        t = 2 * math.pi * i / NUM_CABINS
        glVertex2f(0, 0)
        glVertex2f(RADIUS * math.cos(t), RADIUS * math.sin(t))
    glEnd()

def draw_stand():
    glColor3f(0.8, 0.8, 0.8)
    glBegin(GL_LINES)

    glVertex2f(-0.35, -0.6)
    glVertex2f(0, 0)

    glVertex2f(0.35, -0.6)
    glVertex2f(0, 0)

    glEnd()

# ---------------- DISPLAY ----------------
def display():
    global angle

    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    draw_ground()

    glTranslatef(0, 0.1, 0)

    draw_stand()
    draw_wheel()

    # cabins
    for i in range(NUM_CABINS):
        glPushMatrix()

        rot = angle + (360 / NUM_CABINS) * i
        glRotatef(rot, 0, 0, 1)
        glTranslatef(RADIUS, 0, 0)
        glRotatef(-rot, 0, 0, 1)

        draw_cabin()

        glPopMatrix()

    glutSwapBuffers()

# ---------------- UPDATE ----------------
def update(v):
    global angle, speed

    angle += speed
    if angle > 360:
        angle -= 360

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

# ---------------- INPUT ----------------
def keyboard(key, x, y):
    global speed
    if key == b'+':
        speed += 0.2
    elif key == b'-':
        speed -= 0.2
    elif key == b'0':
        speed = 0

# ---------------- INIT ----------------
def init():
    glClearColor(0, 0, 0, 1)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1, 1, -1, 1)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(700, 700)
    glutCreateWindow(b"Simple Ferris Wheel")

    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutTimerFunc(0, update, 0)

    glutMainLoop()

main()