# An iterator in Python is an object that contains a countable number of values and can be iterated upon, meaning that you can traverse through all the values. Technically, an iterator is an object which implements the iterator protocol, which consists of the methods __iter__() and __next__().
# __iter__(): This method initializes the iterator. It is called once at the start of iteration.
# __next__(): This method returns the next value and is called for each element in the 

class MyItertor:
     def __init__(self,data):
          self.data=data
          self.index=0

     def __iter__(self):
          return self

     def __next__(self):
          if self.index < len(self.data):
               result=self.data[self.index]
               self.index+=1
               return result

          else:
               raise StopIteration


List=[1,2,3,4]

iterator=MyItertor(List)

for item in iterator:
     print(item)
                
