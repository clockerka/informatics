def generate(numRows):
    spisochekkggimcooked67bruh = [0] * numRows
    for i in range(numRows):
        spisochekkggimcooked67bruh[i] = [1] * (i + 1)
    for fileofish in range(2, numRows):
        for bomboclatwallahi in range(1, fileofish):
            spisochekkggimcooked67bruh[fileofish][bomboclatwallahi] = (spisochekkggimcooked67bruh[fileofish - 1][bomboclatwallahi - 1] + spisochekkggimcooked67bruh[fileofish - 1][bomboclatwallahi])
    return spisochekkggimcooked67bruh