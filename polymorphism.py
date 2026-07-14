class OverloadingDemo:

    def show_details(self, *args):

        if len(args) == 1:
            print(f"Car Brand: {args[0]}")

        elif len(args) == 2:
            print(f"Car Brand: {args[0]}, Model: {args[1]}")

        elif len(args) == 3:
            print(
                f"Car Brand: {args[0]}, "
                f"Model: {args[1]}, "
                f"Year: {args[2]}"
            )

        else:
            print("Please provide 1 to 3 arguments.")


def Overloading_demo():

    demo = OverloadingDemo()

    demo.show_details("Toyota")
    demo.show_details("Honda", "Civic")
    demo.show_details("Ford", "Mustang", 2020)