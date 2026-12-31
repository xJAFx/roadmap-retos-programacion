



# Ejercicio Extra

def is_palindrome(str):
  test = str

  split_str = []
  
  for char in str:
    if char != " ":
      split_str.append(char)

  joined_str = "".join(split_str)
  
  split_test = []
  
  for char in test:
    if char != " ":
      split_test.append(char)
  
  split_test.reverse()
  result = "".join(split_test)
  
  return result == joined_str

def is_anagram(str1, str2):

  test1 = str1.lower()
  test2 = str2.lower()

  if len(test1) != len(test2):
    return "It is not an Anagram"
  
  is_it_true = True

  for char in test1:
    if test1.count(char) != test2.count(char):
      is_it_true = False
      return "It is not an Anagram"

  return "It's an Anagram"

def is_isogram(str):

  test = str.lower()

  for char in test:
    if test.count(char) > 1:
      return f"It's not an Isogram '{char}' exists {test.count(char)} times"

  return "It's an Isogram"