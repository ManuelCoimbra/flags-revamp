#!/usr/bin/env python3
"""The flags of the self-governing regions of Slovakia, plain fields after the regions' own by-laws; 2:3.

Most are quartered the Scandinavian way: the hoist takes a third, like the flag of Košice.
"""
from draw_flags import rect

YELLOW, BLUE, RED, GREEN, WHITE = "#fddb25", "#0366ac", "#cd2c21", "#2f9a3c", "#fff"


def quartered(a, b, c, d):
    return lambda: (600, 400, rect(0, 0, 200, 200, a) + rect(200, 0, 400, 200, b) + rect(0, 200, 200, 200, c) + rect(200, 200, 400, 200, d))


def striped(*parts):
    def draw():
        out, y, unit = "", 0, 400 / sum(n for n, _ in parts)
        for n, colour in parts:
            out += rect(0, round(y, 2), 600, round(n * unit, 2), colour)
            y += n * unit
        return 600, 400, out
    return draw


DRAWN = {
    "SK-BC": quartered(BLUE, WHITE, WHITE, RED),
    "SK-BL": quartered(YELLOW, BLUE, BLUE, WHITE),
    "SK-NI": quartered(BLUE, YELLOW, RED, BLUE),
    "SK-PV": striped((2, WHITE), (1, YELLOW), (1, BLUE), (2, RED)),
    "SK-TA": striped((2, BLUE), (1, YELLOW), (1, BLUE), (1, YELLOW), (1, BLUE), (1, YELLOW), (2, BLUE)),
    "SK-TC": striped((1, BLUE), (2, WHITE), (2, RED), (1, BLUE)),
    "SK-ZI": quartered(YELLOW, BLUE, GREEN, RED),
}
