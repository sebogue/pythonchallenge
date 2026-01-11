# 1xx6 
# mercredi est un 1er janvier
# année bissextile

import datetime

def is_leap(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True  # C'est une année bissextile
    return False
def is_thursday(date):
    if date.weekday() == 3:
        return True
    return False
def ends_with_six(year):
    if year%10==6:
        return True
    return False
    
# on peut tout tester entre 1006 et 1996
possibilities = []
for year in range(1006, 1997):
    if is_leap(year) and is_thursday(datetime.date(year, 1, 1)) and ends_with_six(year):
        possibilities.append(year)
print(possibilities)

# on remarque aussi le message he ain't the youngest, he is the second dans le code source
print(possibilities[-2])

# or l'année est 1756 et il s'agit d'un 26 janvier

# on doit associer cette date à une personne (probablement une célébrité) vu le titre whom?
# En faisant des recherches j'ai trouvé que Mozart est né cette journée
