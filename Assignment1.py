#Functional programming with map, filter, reduce
from functools import reduce
numbers = [1,2,3,4,5]

squares = list(map(lambda x: x*x, numbers))
print(f"squares: {squares}")
evens = list(filter(lambda x: x%2==0, numbers))
print(f"evens: {evens}")
total = reduce(lambda a,b: a+b, numbers)
print(f"total: {total}")

# output
# squares: [1, 4, 9, 16, 25]
# evens: [2, 4]
# total: 15


#list comprehensions, dict comprehensions, nested comprehensions
list_comp = [x*2 for x in range(5)]         
print(f"list_comp: {list_comp}")
dict_comp = {x: x*x for x in range(5)}      
print(f"dict_comp: {dict_comp}")
nested = [[i*j for j in range(3)] for i in range(3)]
print(f"nested: {nested}")

# output
# list_comp: [0, 2, 4, 6, 8]
# dict_comp: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
# nested: [[0, 0, 0], [0, 1, 2], [0, 2, 4]]

#sorting, grouping, pipelines
from itertools import groupby
items = [
  {'name':'A','dept':'x'},{'name':'B','dept':'y'},{'name':'C','dept':'x'}
]
# sorting
sort_by_dept = sorted(items, key=lambda i: i['dept'])
print(f"sort_by_dept: {sort_by_dept}")
# grouping
groups = {k: list(g) for k,g in groupby(sort_by_dept, key=lambda i: i['dept'])}
print(f"groups: {groups}")

# pipelines

data = ['1', '2', '3', '4']

converted = [int(s) for s in data]
print(f"converted: {converted}")  

filtered = [n for n in converted if n % 2 == 0]
print(f"filtered: {filtered}") 

mapped = [n * 10 for n in filtered]
print(f"mapped: {mapped}") 

result = [int(s) * 10 for s in data if int(s) % 2 == 0]
print(f"pipeline: {result}")  # [20, 40]
#output
# converted: [1, 2, 3, 4]
# filtered: [2, 4]
# mapped: [20, 40]
# pipeline: [20, 40]

#File I/O with text, JSON, CSV
#Text files
with open('sample.txt','w',encoding='utf-8') as f:
    f.write('hello\nline2\n')
with open('sample.txt',encoding='utf-8') as f:
    print(f.read())

rows = [{'name':'Alice','age':30},{'name':'Bob','age':22}]
#JSON files
import json

with open('data.json','w',encoding='utf-8') as f:
    json.dump(rows,f,indent=2)
with open('data.json',encoding='utf-8') as f:
    print(json.load(f))

#CSV files
import csv
with open('data.csv','w',newline='',encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['name','age'])
    writer.writeheader(); writer.writerows(rows)
with open('data.csv',encoding='utf-8') as f:
    print(list(csv.DictReader(f)))