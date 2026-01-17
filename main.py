class my_list_class():

    def __init__(self):
        self.start = None
        self.counter = 0

    def push(self, value):
        e = my_element(value)
        if self.start == None:
            self.start = e  # указатель
        else:
            next = self.start
            while next.pointer is not None:
                next = next.pointer
            next.pointer = e
        self.count()

    def pop(self, value):
        # идем по списку элементов до тех пор, пока следующий элемент не станет равен искомому
        # после того, как мы нашли указатель текущего элемента меняем на указатель следующего за искомым
        next = self.start
        if self.start is None:
            return
        if self.start.value == value:
            self.start = self.start.pointer
            self.pop(value)
            return
        while next.pointer.value != value:
            next = next.pointer
            if next.pointer is None:
                return
        next.pointer = next.pointer.pointer
        self.pop(value)

    def print(self):
        if self.start == None:
            print(None)
        else:
            next = self.start
            while next.pointer is not None:
                print(next.value, end=' ')
                next = next.pointer
            if next.value:
                print(next.value)

    def count(self):
         self.counter += 1
         return self.counter

    def get_element_by_id(self,id):
        # идем по списку до тех пор, пока индекс элемента в массиве не совпадет с заданным индексом
        count = 1
        if self.start == None:
            print(None)
        else:
            if id == 1:
                return self.start.value
            else:
                next = self.start
                while next.pointer is not None and count != id:
                    next = next.pointer
                    count += 1
                return next.value

class my_element():

    def __init__(self, value):
        self.value = value
        self.pointer = None


my_list = my_list_class()

i = int(input())

[my_list.push(int(x)) for x in input().split()]

if (my_list.count()-1) % 2 == 0:
    print(my_list.get_element_by_id(my_list.count() // 2))
else:
    print(my_list.get_element_by_id(my_list.count() // 2))
