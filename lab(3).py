#(3)Simulate the Monkey and Banana Problem to determine the sequence of actions required for the monkey to obtain the bananas.
monkey = "Floor"
box = "Room"
banana = "Hanging"
print("Monkey and Banana Problem")
print("1. Monkey moves to the box")
monkey = "Near Box"
print("2. Monkey pushes the box under the banana")
box = "Under Banana"
print("3. Monkey climbs onto the box")
monkey = "On Box"
print("4. Monkey grabs the banana")
if monkey == "On Box" and box == "Under Banana":
    banana = "Obtained"
    print("Monkey got the banana successfully!")
else:
    print("Monkey cannot get the banana")
print("Final Status:", banana)
