#(4)Develop a recursive solution for the Towers of Hanoi puzzle to move disks between towers following the given constraints.
def hanoi(n, source, auxiliary, destination):
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        return
    hanoi(n-1, source, destination, auxiliary)
    print("Move disk", n, "from", source, "to", destination)
    hanoi(n-1, auxiliary, source, destination)
n = int(input("Enter number of disks: "))
hanoi(n, 'A', 'B', 'C')
