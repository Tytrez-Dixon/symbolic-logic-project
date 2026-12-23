'''
-------------------------------------------------------------------------------
Author: Tytrez Dixon
Date Created: 12/22/2026
Date Modified:

This file is an attempt to build compound prepositions seen in symbolic logic.
Basic prepositions are created using the operation methods, and then
brought together to create compound preopositons.
-------------------------------------------------------------------------------
'''


def negation(variable):
    '''
    Return the negation of the given variable (e.g. NOT p)
    '''
    return not variable

def conjunction(variable_p, variable_q):
    '''
    Return the conjunction of p and q (p AND q)
    '''
    return variable_p and variable_q

def disjunction(variable_p, variable_q):
    '''
    Return the disjunction of p and q (p OR q)
    '''
    return variable_p or variable_q

def exclusive_or(variable_p, variable_q):
    '''
    Return the exclusive disjunction of p and q (p XOR q)
    '''
    return variable_p ^ variable_q

def conditional(variable_p, variable_q):
    '''
    Return the conditional of p and q (IF p, THEN q)
    '''
    if (variable_p is True and variable_q is True):
        return True

    elif (variable_p is True and variable_q is False):
        return False

    elif (variable_p is False and variable_q is True):
        return True

    else:
        return True

def biconditional(variable_p, variable_q):
    '''
    Return the biconditional of p and q (p IFF q; p IF AND ONLY IF q)
    '''
    if variable_p is variable_q:
        return True

    else:
        return False