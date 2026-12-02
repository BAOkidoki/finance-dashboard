import pandas as pd

def variance(actual,budget):

    if budget == 0:
        return 0

    return ((actual-budget)/budget)*100


def gross_margin(gp,revenue):

    if revenue == 0:
        return 0

    return gp/revenue*100


def net_margin(np,revenue):

    if revenue == 0:
        return 0

    return np/revenue*100


def expense_ratio(expense,revenue):

    if revenue == 0:
        return 0

    return expense/revenue*100


def achievement(actual,budget):

    if budget == 0:
        return 0

    return actual/budget*100