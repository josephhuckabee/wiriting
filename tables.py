import csv

table1= [
 ['Author Name','Date Published','Number Sold', 'Total Revenue'],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847],
 ['Rebecca Black',2012,6000001, 73638236423847]
]


with open('table1.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(table1)
