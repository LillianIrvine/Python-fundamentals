def gcd_calculator(a, b):
  while b !=0:
    a, b = b, a % b
  return a

def addTwo(a, b):
	c = a + b
	return c
