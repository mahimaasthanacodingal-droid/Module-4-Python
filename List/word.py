def match_words(words):
	c = 0
	lst = []
	for i in words:
		if len(i) > 1 and i[0] == i[-1]:
			c += 1
			lst.append(i)
	
	print("List of words with first and last character same\n", lst)
	return c
	
count = match_words(['abc', 'cfc','xyz', 'aba', '1221', 'level','madam'])
print("Number of words having first and last character same:", count)
