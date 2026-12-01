
def HASH_algo(char, value):
    value += ord(char)
    value *= 17
    value = value % 256
    return value
    


steps_strings = [""]
with open('example.txt') as f:
    steps_strings = f.read().split(',')

value = 0
for step_string in steps_strings:
    tmp_value = 0
    for char in step_string:
        tmp_value = HASH_algo(char, tmp_value)
    print(f"String {step_string} becomes {tmp_value}")
    value+=tmp_value
        
print(value)