variable_1 = "Das ist eine Variable"
Variable_1 = "Das ist eine andere Variable"
1_variable = "Keine Zahlen am Anfang einer Variable erlaubt"
vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv = "Beliebig lang"
pass = "Es gibt reservierte Wörter, die Variablennamen nicht sein dürfen"


# einzeiliger Kommentar
"""
mehrzeiliger
Kommentar
(eigentlich mehrzeiliger String)
"""
variable = """
my multiline
string
"""

while True:
    # Tab indentation notwendig
    if False:
        pass
    if True:
        break

print(1)
print(2)
# alternativ
print(1); print(2)

# '\' wenn Zeilenumbruch, wo normalerweise es kein Umbruch gibt
print( \
    sum([1, 2]) \
)


