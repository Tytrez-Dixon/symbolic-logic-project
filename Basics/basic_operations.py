'''
-------------------------------------------------------------------------------
Author: Tytrez Dixon
Date Created: 12/21/2026
Date Modified: 

This file is an experiment to see if the truth tables for the basic symbolic 
logicoperations (i.e. conjunction, disjunction, exclusive or, conditional, and 
biconditional) can be purely replicated in code. "Purely" meaning without 
the use of user-created methods.
-------------------------------------------------------------------------------
'''

print()
# Conjunction (AND; p ^ q; p AND q)
print("--------Conjuction (AND)--------")
print(True  and True)
print(True  and False)
print(False and True)
print(False and False)
print()

# Disjunction (OR; p v q; p OR q)
print("--------Disjunction (OR)--------")
print(True  or True)
print(True  or False)
print(False or True)
print(False or False)
print()

# Exclusive OR (XOR; p ⊕ q; p XOR q)
print("--------Exclusive OR (XOR)--------")
print(True  ^ True)
print(True  ^ False)
print(False ^ True)
print(False ^ False)
print()

# Conditional (IF; p -> q; IF p, THEN q)


# Biconditional (IFF; if and only if; p <-> q; p IFF q)
