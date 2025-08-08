#1

# text = 'hello world'
# text_gen = [char.upper() for char in text]
# print("".join(text_gen))

#------------------------------------------------------

#2.

# text = 'HeLlo wORlD'
#
# text_gen1 = [char for char in text if char.isupper()]
# text_gen2 = [char for char in text if char.islower()]
#
# print(text_gen1)
# print(text_gen2)

#-------------------------------------------------------------

#3

# nums = [num**3 for num in range(1, 21)]
# print(nums)

#-----------------------------------------------------------

#4.

from concurrent.futures import ProcessPoolExecutor
#
# def divide_if_even(num):
#     if num % 2 == 0:
#         return num / 2
#
#
# if __name__ == '__main__':
#     numbers = range(1, 21)
#
#
#
#     with ProcessPoolExecutor() as executor:
#         results = list(executor.map(divide_if_even, numbers))
#
#     results = [x for x in results if x is not None]
#     print(results)

#---------------------------------------------------------------

#5.

# def square(num):
#     return num, num**2
#
# if __name__ == '__main__':
#     numbers = range(1,11)
#
#
#     with ProcessPoolExecutor() as executor:
#         result = {x: y for x, y in executor.map(square, numbers)}
#     print(result)


#-------------------------------------------------

#6.

# def make_key_value_letters(char):
#         return char, char.upper()
#
# if __name__ == '__main__':
#     text = 'salom dunyo'
#
#
#     with ProcessPoolExecutor() as executor:
#         result = {k:v for k, v in executor.map(make_key_value_letters, text) }
#
#     print(result)


#------------------------------------------------------


#7.

from multiprocessing import Process
from operator import index


#
# def calculate_sum(ls: list):
#     i = 0
#     summ = 0
#     while i < len(ls):
#         summ += ls[i]
#         i += 1
#     print(f"Summa: {summ}")
#
#
# if __name__ == '__main__':
#     p1 = Process(target=calculate_sum, args=([1,2,3,4,5,6,7,8,9,10],))
#     p1.start()
#     p1.join()

#----------------------------------------------------------------

#8.

# def iterate_through_values(ls: list):
#     if len(ls) > 1:
#         print(ls[1:] + [ls[0]])
#     else:
#         print(ls)
#
# if __name__ == '__main__':
#     p1 = Process(target=iterate_through_values, args=([1,2,3,4,5,6,7,8,9,10],))
#     p1.start()
#     p1.join()


#------------------------------------------------------

#9.

# def find_max_and_min(ls: list):
#     print(f"Maximal qiymat: {max(ls)}")
#     print(f"Minimal qiymat: {min(ls)}")
#
#
#
# if __name__ == '__main__':
#     p1 = Process(target=find_max_and_min, args=([1,2,3,4,5,6,7,8,9,10],))
#     p1.start()
#     p1.join()


#--------------------------------------------------------

#10.

# def find_intended_value_from_list(ls: list, value: int):
#     try:
#         index1 = ls.index(value)
#         print(f"{value} -> {index1} indeksda turibdi")
#     except ValueError:
#         print("Qiymat topilmadi!")
#
#
# if __name__ == '__main__':
#     value = int(input("Qiymat kiriting: "))
#     p1 = Process(target=find_intended_value_from_list, args=([1,2,3,4,5,6,7,8,9,10], value))
#     p1.start()
#     p1.join()


#------------------------------------------------------------------------

#11.


# def find_unique_values(ls: list):
#     print(list(set(ls)))
#
#
# if __name__ == '__main__':
#     p1 = Process(target=find_unique_values, args=([1,1,2,3,3,4,5,5,6,7,8,9],))
#     p1.start()
#     p1.join()


#---------------------------------------------------------

#12.

# def reverse_words(ls: list):
#     ls_new = []
#     for i in ls:
#         rev = list(reversed(i))
#         ls_new.append("".join(rev))
#     print(ls_new)
#
#
# if __name__ == '__main__':
#     p1 = Process(target=reverse_words, args=(['Nodir', 'adsss', 'polat', 'alemdar'],))
#     p1.start()
#     p1.join()


#-------------------------------------------------------------------

#13.

# def find_the_largest_word(ls: list):
#     largest = ""
#     for word in ls:
#         if len(word) > len(largest):
#             largest = word
#     return largest
#
#
# if __name__ == '__main__':
#     p1 = Process(target=print(find_the_largest_word(['Nodir', 'adsss', 'polat', 'alemdar'])))
#     p1.start()
#     p1.join()