r = 255
g = 165
b = 0
print(f"rgb({r}, {g}, {b})")

name = "orange"
print(f"{name} is rgb({r}, {g}, {b})")

total = r + g + b
print(total)

if total > 600:
    print("light")
elif total > 300:
    print("medium")
else:
    print("dark")


def brightness(r, g, b):
    """Return the three channels added together."""
    return r + g + b


print(brightness(255, 165, 0))
print(to_css(255, 165, 0))
print(to_css(0, 128, 128))