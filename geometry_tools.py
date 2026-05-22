def is_right_triangle(a, b, c):
  triangle = False
  if a**2 + b**2 == c**2:
    triangle = True
  return triangle
  
def circle_area(r):
	area = 3.14 * (r**2)
	return area

def rectangle_perimeter(l, w):
	perimeter = l + l + w + w
	return perimeter