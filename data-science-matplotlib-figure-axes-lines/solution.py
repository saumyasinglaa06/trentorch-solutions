import matplotlib.pyplot as plt
from typing import Any
from numpy.typing import ArrayLike


def line_chart(x, y, title, xlabel, ylabel):
    fig, ax = plt.subplots()

    ax.plot(x, y)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True)

    return fig, ax


def add_line(ax, x, y, label, color):
    line, = ax.plot(x, y, label=label, color=color)

    ax.legend()

    return line


def line_data(ax):
    data = []

    for line in ax.lines:
        xs = line.get_xdata().tolist()
        ys = line.get_ydata().tolist()

        data.append((xs, ys))

    return data


def style_line(line, color, linestyle, linewidth, marker):
    line.set_color(color)
    line.set_linestyle(linestyle)
    line.set_linewidth(linewidth)
    line.set_marker(marker)

    return line
