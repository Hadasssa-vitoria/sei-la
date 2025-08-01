
matricula = 14528745
vai_lanchar = False
date = '08/08/2025'

print('matricula:', matricula, "vai_lanchar:", vai_lanchar, date)

matricula2 = 85775843933
vai_lanchar2 = True
date2 = '08/08/2025'

print('matricula:', matricula2, "vai_lanchar2:", vai_lanchar2, date2)


class Estudante:
    def __init__(self, matricula, vai_lanchar, date_lanchar):
        self.matricula = matricula
        self.vai_lanchar = vai_lanchar
        self.date_lanchar = date_lanchar

    def lanche(self):
        if self.vai_lanchar:
            print(self.matricula, "vai lanchar", self.date_lanchar)
        else:
            print(self.matricula, "não vai lanchar", self.date_lanchar)


estudante = Estudante(85775843933, True, '08/08/2025')
estudante.lanche()

