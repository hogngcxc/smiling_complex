from pygame import *
from engine import *

WIDTH, HEIGHT = 512, 512
DIMENSION = 8

screen = display.set_mode((WIDTH, HEIGHT))

IMAGES = {}

def load_assets():
    pieces = ['wp', 'wR', 'wN', 'wB', 'wK', 'wQ', 'bp', 'bR', 'bN', 'bB', 'bK', 'bQ']
    for piece in pieces:
        path = f"images/{piece}.png"

        try:
            img = image.load(path)
            transform.scale(img, (64, 64))
            IMAGES[piece] = img
        except:
            print("Зоображення не знайдено")


def draw_board():
    for col in range(8):
        for row in range (8):

            if (row + col) % 2 == 0:
                draw.rect()
            else:
                draw.rect()

def draw_board(screen):
    colors = [Color("white"), Color("gray")]
    for r in range(8):
        for c in range(8):
            color = colors[((r + c) % 2)]

Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE))
