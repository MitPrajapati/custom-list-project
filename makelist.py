import ctypes
class MyList:
    def __init__(self):
        self.size = 0  #actual element store
        self.capacity = 1  #total memory slot
        self.A = self._make_array(self.capacity)  #array memory block

    def _make_array(self,capacity):
        return (capacity*ctypes.py_object)()
    
    def __len__(self):
        return self.size

    def append(self,item):
        if self.size == self.capacity:
            self.__resize(self.capacity*2)
        self.A[self.size]=item 
        self.size = self.size + 1            

    def __resize(self,new_capacity):
        B = self._make_array(new_capacity)
        self.capacity = new_capacity
        #copy the Content from a to b
        for i in range(self.size):
            B[i] = self.A[i]
        #reassign A
        self.A = B

    def __str__(self):
        result = ''
        for i in range(self.size):
            result = result +  str(self.A[i]) + ','
        return '[' + result[:-1] + ']'

    def __getitem__(self,index):
        if 0 <= index < self.size:
            return self.A[index]
        else:
            raise IndexError('Index out of range')
    def pop(self):
        if self.size == 0:
            raise IndexError("empty list")
        removed_item = self.A[self.size - 1]
        self.size = self.size - 1
        return removed_item

    def insert(self,index,item):
        if self.size == self.capacity:
            self.__resize(self.capacity*2)
        for i in range(self.size-1,index-1,-1):
            self.A[i+1] = self.A[i]
        self.A[index] = item
        self.size = self.size + 1
        
    def remove(self, item):
        for i in range(self.size):
            if self.A[i] == item:
                for j in range(i,self.size-1):
                    self.A[j] = self.A[j+1]
                self.size -= 1
                return
        raise ValueError("Value not in list")
    def clear(self):
        self.size = 0
        self.capacity = 1
    def index(self,item):
        for i in range(self.size):
            if self.A[i] == item:
                return i  
            
        raise ValueError(f'{item} not in list')

    def __delitem__(self,index):
        if 0<=index<self.size:
            for i in range(index,self.size-1):
                self.A[i] = self.A[i+1]
            self.size = self.size - 1
    def __setitem__(self,index,value):
        if 0<=index<self.size:
            self.A[index] = value
        else:
            raise IndexError('index not in list')
    def __contains__(self, item):
        for i in range(self.size):
            if self.A[i] == item:
                return True
        return False
    def reverse(self):
        left = 0
        right = self.size-1
        for i in range(left,self.size//2):
                temp = self.A[i]
                self.A[i] = self.A[right]
                self.A[right] = temp
                right -= 1
    def count(self,item):
        count = 0
        for i in range(self.size):
            if self.A[i] == item:
                count = count + 1
        return count
    def extend(self,other):
        for i in range(other.size):
            self.append(other[i])

    def __iter__(self):
        self.index = 0
        return self
    def __next__(self):
        if self.index < self.size:
            value = self.A[self.index]
            self.index += 1
            return value
        else:
            raise StopIteration
            
           
l = MyList()
l.append(10)
l.append(10)
l.append(20)
l.append(30)
l.append(40)
l.append(50)
# print(50 in l)
# print(l.reverse())
print(l.count(10))
# l.append(320)
# l.append('String')
# print(len(l))
# print(l.pop())
# print(l.insert(1,'mit'))
# print(l.remove(20))
# print(l.clear())
# print(l.pop())
# del l[1]
# l[2] = 2000

print(l)
# print(l.index(40))
# print(l[2])


l2 = MyList()
l2.append(500)
l2.append(900)
print(l2)
l.extend(l2)
