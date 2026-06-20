import csv
def csv_writer(filename, data):
    with open (filename, 'w',newline="") as f:
        write = csv.writer(f)
        write.writerow(data)
def csv_reader(filename):
        with open (filename,'r') as f:
            read = csv.reader(f)
            b = []
            for x in read:
                print(x)
            return x
def csv_appender(filename, data):
    with open (filename, 'w',newline="") as f:
        write = csv.writer(f)
        write.writerow(data)
def csv_lister(object):
    list = []
    for x in object:
        list.append(x)
    return list
csv_reader("students_name_temp.csv")
