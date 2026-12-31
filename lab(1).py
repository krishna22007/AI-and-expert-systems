#(1)Design an intelligent agent for a smart home environment that perceives environmental conditions and performs appropriate actions.
temperature = int(input("Enter room temperature: "))
light = input("Is it dark? (yes/no): ").lower()
motion = input("Is anyone in the room? (yes/no): ").lower()
print("\nSmart Home Agent Actions")
if temperature > 30:
    print("Fan is turned ON")
else:
    print("Fan is turned OFF")
if light == "yes" and motion == "yes":
    print("Light is turned ON")
else:
    print("Light is turned OFF")
if motion == "no":
    print("Security system is activated")
else:
    print("Someone is at home. Security system is in normal mode")
if temperature > 35:
    print("Warning: Room temperature is too high!")
print("\nSmart Home Agent completed its work.")
