library=['Atomic habits','Secret','Cloud castle','Wings of fire','Rich dad poor dad']
print(library)
library.extend(['Arabian nights','Law of attraction'])
print(library)
library.remove('Secret')
print(library)
print("Total number of books in library are:", len(library))
print('Wings of fire' in library)
print("Sorted list is:", sorted(library))
