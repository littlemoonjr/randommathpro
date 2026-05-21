import time

class Quad_Func():
    def __init__(self):
        self.first_form = { # Factored Form
            "A": input("Give [a] value: "),
            "B": input("Give [b] value: "),
            "C": input("Give [c] value: "),
        }

        self.first_form["str_format"] = self.first_form["A"] + "x² + " + self.first_form["B"] + "x + " + self.first_form["C"]
        print("Your starting out function is:", self.first_form["str_format"],"for standard form.")

        self.second_form = {}

        self.vertex_form()

    def solutions(self) -> bool:
        # b² - 4ac

        A_Int = float(self.first_form["A"])
        B_Int = float(self.first_form["B"])
        C_Int = float(self.first_form["C"])

        D = (B_Int**2) - 4*(A_Int*C_Int)

        print("Solutions:", D)

        if D < 0:
            # no solutions, whaaa

            print("No point in wasting time, there are no solutions.")
            return False
        else:
            self.first_form["discriminant"] = D

            return True
            

    def vertex_form(self):
        # Factor A out of A & B

        A_Int = float(self.first_form["A"])
        B_Int = float(self.first_form["B"])
        C_Int = float(self.first_form["C"])

        B_Int = B_Int/A_Int

        perfect_square = (B_Int/2)**2
        # actual A right now is 1, so we're using old A
        taken_out = A_Int*-perfect_square

        C_Int = C_Int + taken_out # new C

        new_B = perfect_square**0.5 # squaring B

        self.second_form["str_format"] = str(A_Int) + "(x + " + str(new_B) + ")² + " + str(C_Int)

        self.second_form["A"] = str(A_Int)
        self.second_form["h"] = str(B_Int)
        self.second_form["k"] = str(C_Int)

        # Vertex 

        self.second_form["Vertex"] = (str(B_Int), str(C_Int))

        # Direction of Opening

        Direction = A_Int > 1 and "Up" or "Down"

        self.second_form["Direction_Of_Opening"] = Direction

        # Axis of Symmetry

        self.second_form["Axis_Of_Symmetry"] = str(B_Int)

        # Max & Min 

        Type = A_Int > 0 and "Maximum" or "Minimum"

        self.second_form["Max/Min"] = Type
        self.second_form["Max/Min_Int"] = str(C_Int)

    def find_y(self, x = None) -> float:
        if x == None:
            x = input("Give x value: ")
        
        x = float(x)

        full_equation = (float(self.second_form["A"]) * (x * float(self.second_form["h"])**2)) + float(self.second_form["k"])

        return full_equation




    def find_x(self, y = None) -> float:
        if y == None:
            y = input("Give y value: ")
        
        y = float(y)

        # 500 = a(x-h)² + k

        new_c = ((float(self.second_form["A"])*float(self.second_form["h"])) ** 2) + float(self.second_form["k"])

        # 500 = ax² + (ah² & k)

        new_y = new_c + y

        # (500 & ah² & k) = ax²

        new_y = new_y/float(self.second_form["A"])

        # total = x²

        total = new_y**0.5

        return total

    def ranges_of_x(self):
        x_z = int(input('Give an x value: ')) # has to be an int in this case otherwise KABOOOOOOM
        print("X | Y")

        for x in range(x_z+1): # including the one we picked 0 to that number
            y = self.find_y(x)

            print(x,y)


print("-- QUADRATIC/STANDARD FORM MENU --")

QuadraticFunction = Quad_Func()

def main_menu():
    print("Starting up..")
    time.sleep(5)
    print("-------------------")
    print("What would you like to do?")
    print("-------------------")
    print("0 - End Communication")
    print("1 - Solutions")
    print("2 - Vertex Form")
    print("3 - Vertex")
    print("4 - Max/Min Value")
    print("5 - Axis Of Symmetry")
    print("6 - Direction Of Opening")
    print("7 - Find Y")
    print("8 - Find X")
    print("9 - Find Ranges of Y")

    Picked = int(input("Input: "))

    # doing this the manual way rather than a dictonary, just because why not

    if Picked == 1:
        QuadraticFunction.solutions()
        main_menu()

    if Picked == 2:
        print("Vertex Form:", QuadraticFunction.second_form["str_format"])
        main_menu()

    if Picked == 3:
        print("Vertex:", QuadraticFunction.second_form["Vertex"])
        main_menu()

    if Picked == 4:
        print("Max/Min:", QuadraticFunction.second_form["Max/Min"] + "| y =", QuadraticFunction.second_form["Max/Min_Int"])
        main_menu()

    if Picked == 5:
        print("Axis Of Symmetry, x =", QuadraticFunction.second_form["Axis_Of_Symmetry"])
        main_menu()

    if Picked == 6:
        print("Direction of Opening:", QuadraticFunction.second_form["Direction_Of_Opening"])
        main_menu()

    if Picked == 7:
        print("Find Y:", QuadraticFunction.find_y())
        main_menu()

    if Picked == 8:
        print("Find X:", QuadraticFunction.find_x())
        main_menu()

    if Picked == 9:
        print("Find Ranges of Y:")
        QuadraticFunction.ranges_of_x()
        main_menu()

    if Picked == 0:
        print("End communication.")

main_menu()
