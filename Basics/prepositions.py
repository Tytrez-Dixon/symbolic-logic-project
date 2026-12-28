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

# ----------------------------------------------
# Define methods for symbolic logic operations.
# ----------------------------------------------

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
    return variable_p is variable_q


# --------------------------------------------------------------------
# Reproduce truth tables to verify function of the preceding methods
# --------------------------------------------------------------------

# # Short-hand variables to represent true and false, respectively
# T = True
# F = False

# # Conjunction truth table
# print()
# print("Conjunction")
# print("--------------")
# print(conjunction(T, T))
# print(conjunction(T, F))
# print(conjunction(F, T))
# print(conjunction(F, F))

# # Verify correct function of negation()
# print()
# print("Negation of Conjunction")
# print("-------------------------")
# print(negation(conjunction(T, T)))
# print(negation(conjunction(T, F)))
# print(negation(conjunction(F, T)))
# print(negation(conjunction(F, F)))

# # Disjunction truth table
# print()
# print("Disjunction")
# print("--------------")
# print(disjunction(T, T))
# print(disjunction(T, F))
# print(disjunction(F, T))
# print(disjunction(F, F))

# # Exclusive or truth table
# print()
# print("Exlcusive Or")
# print("--------------")
# print(exclusive_or(T, T))
# print(exclusive_or(T, F))
# print(exclusive_or(F, T))
# print(exclusive_or(F, F))

# # Conditional truth table
# print()
# print("Conditional")
# print("--------------")
# print(conditional(T, T))
# print(conditional(T, F))
# print(conditional(F, T))
# print(conditional(F, F))

# # Biconditional truth table
# print()
# print("Biconditional")
# print("--------------")
# print(biconditional(T, T))
# print(biconditional(T, F))
# print(biconditional(F, T))
# print(biconditional(F, F))