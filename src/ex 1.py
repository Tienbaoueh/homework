# 1.Write python program:
# a)Convert two lists into a dictionary
keys = ['Tên', 'Tuổi', 'Nơi Sinh']
values = ['Bảo', 18, 'Gia Lai']
my_dict = dict(zip(keys, values))
print(my_dict)
# b)Merge two Python dictionaries into one
dict1 = {'a': 100, 'b': 200}
dict2 = {'c': 300, 'd': 400}
for key in dict2:
  value = dict2[key]
  dict1[key] = value
print(dict1)
# c)Print the value of key ‘history’ from the below dict {‘id’:4, ’history’:’sample’, ’price’:73}
sample_dict = {'id': 4, 'history': 'sample', 'price': 73}
history_value = sample_dict['history']
print(history_value)
# a)Initialize dictionary with default values
keys = ['Toán', 'Lý', 'Anh']
default_value = 0
scores = dict.fromkeys(keys, default_value)
print(scores)
# b)Create a dictionary by extracting the keys from a given dictionary
original_dict = {'Tên': 'Bảo', 'Tuổi': 18, 'Nơi sinh': 'Gia Lai', 'Công Việc': 'student'}
keys_to_extract = ['Tên', 'Công Việc']
new_dict = {key: original_dict[key] for key in keys_to_extract}
print(new_dict)
# c)Delete a list of keys from a dictionary
my_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
keys_to_delete = ['b', 'd']
my_dict = {key: value for key, value in my_dict.items() if key not in keys_to_delete}
print(my_dict)
# d)Check if a value exists in a dictionary
my_dict = {'a': 10, 'b': 20, 'c': 30}
value_to_find = 20
if value_to_find in my_dict.values():
    print(f"Có , giá trị '{value_to_find}' tồn tại trong từ điển.")
else:
    print(f"Không , giá trị '{value_to_find}' không tồn tại .")
# e)Rename key of a dictionary
my_dict = {'name': 'Bảo', 'age': 18}
my_dict['firstName'] = my_dict.pop('name')
print(my_dict)
# f)Get the key of a minimum value from the following dictionary {‘a’:4, ’b’:18, ’c’:73}
my_dict = {'a': 12, 'b': 9, 'c': 2, 'd':6 }
min_key = min(my_dict, key=my_dict.get)
print(min_key)
# a)Change value of a key in a nested dictionary
student_data = {
    'id': 28604,
    'name': 'Bảo',
    'scores': {
        'math': 8.0,
        'physics': 9.0
    }
}
student_data['scores']['math'] = 9.0
print(student_data)