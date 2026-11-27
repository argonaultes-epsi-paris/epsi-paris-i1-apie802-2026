def display(msg):
    print(msg)
    
def super_display():
    return display
    
result_super_display = super_display()
print(type(result_super_display))

super_display()("hello")
display("hello")

print(type(super_display))
print(type(display))