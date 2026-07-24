class Fridge:
    isOpened = False
    foods = []
    def open(self):
        self.isOpened = True
        print('[ OK ] 냉장고 문이 열렸습니다.')

    def put(self,thing):
        if self.isOpened:
            self.foods.append(thing)
            print(f'[ OK ] 냉장고에 음식({thing})을 넣었습니다.)')
        else:
            print(f'[ FAIL ] 냉장고 문이 닫혀 있어서 음식({thing})을 넣을 수 없습니다.')
    def close(self):
        self.isOpened = False
        print('[ OK ] 냉장고 문을 닫았습니다.')

class Food:
    pass


LG = Fridge()
print(LG.isOpend)