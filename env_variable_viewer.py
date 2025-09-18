import os  # Importing os module to work with environment variables and file operations


class Env_viewer:
    """
    A class to view, search, add, update, delete and export environment variables.
    """

    def __init__(self, get_env_variable, get_variable_value, option):
        # Initialize variables for environment variable name, value, and selected menu option
        self.get_env_variable = get_env_variable
        self.get_variable_value = get_variable_value
        self.option = option
        # A simple line divider used for formatting output
        self.simple_line = f"\n{('-'*30)}"

    @classmethod
    def menu(self):
        """
        Display the main menu options to the user.
        """
        print()
        menu_list = [
            ("=" * 30),
            "ENVIRONMENT VARIABLE VIEWER",
            ("=" * 30),
            "1. View all environment variables",
            "2. Search a variable ",
            "3. Add new varible",
            "4. Update a variable ",
            "5. Delete a variable",
            "6. Export variables to files",
            "7. Exit",
        ]
        # Print each item in the menu
        for item in menu_list:
            print(item)

    def get_option(self):
        """
        Prompt the user to choose a valid menu option (1-7).
        Keeps asking until a valid input is provided.
        """
        Env_viewer.menu()
        while True:
            print("\n     GETTING OPTION....")
            try:
                self.option = int(input("Choose option form 1 to 7: "))
            except ValueError:
                print("Provide an valid integer")
            else:
                if 0 < self.option <= 7:
                    return self.option
                else:
                    print("You didn't provide valid option")

    def view_env_variables(self):
        """
        Display all environment variables available on the system.
        """
        print(
            f"{self.simple_line}\nFollowing are the availble Environment Variables{self.simple_line}"
        )
        # Loop through all environment variables and print them
        for varialbe, value in os.environ.items():
            print(f"{varialbe} = {value}")

    def search_env_variable(self):
        """
        Search for a specific environment variable and display its value if found.
        """
        print(f"{self.simple_line}\nSearch new variable{self.simple_line}")
        self.get_env_variable = input("Enter variable name to search: ").strip().upper()
        self.get_variable_value = os.getenv(self.get_env_variable)
        if self.get_variable_value:
            print(f"{self.get_env_variable} =  {self.get_variable_value}")
        else:
            print(f"Variable Not Found")

    def add_new_variable(self):
        """
        Add a new environment variable if it does not already exist.
        """
        print(f"{self.simple_line}\nAddin new variable{self.simple_line}")
        self.get_env_variable = input("Enter variable name: ").strip().upper()
        self.get_variable_value = input("Enter variable value: ").strip()
        variable_name = os.getenv(self.get_env_variable)
        if not variable_name:
            # Add new variable to environment
            os.environ[self.get_env_variable] = self.get_variable_value
            print(f"New {self.get_env_variable} is added successfully")
        else:
            print(f"FAIL! to add. {self.get_env_variable} already availiable")

    def export_variables_to_file(self):
        """
        Export all environment variables to a text file.
        Warn user if file already exists.
        """
        print(f"{self.simple_line}\nExpoting... to the file{self.simple_line}")
        getted_file_name = input(
            "Enter file name to save environment variables "
        ).strip()
        file_name = f"{getted_file_name}.txt"
        file_path = os.path.exists(file_name)
        if file_path:
            print(f"WARNNING....\n File aready exits do you want to over write it")
            opinion = input("\nEnter any key or letter for YES and NO for NOT : ")
        # Write variables to file if new file or user wants to overwrite
        if not file_path or not opinion.lower() == "no":
            with open(file_name, "w", encoding="utf-8") as file:
                for variable, value in os.environ.items():
                    row = f"{variable} = {value} \n"
                    file.write(row)
            print("File export successfulluy")
        else:
            print("File does not exported")

    def update_env_variable(self):
        """
        Update the value of an existing environment variable.
        """
        print(f"{self.simple_line}\nUpdate environment varable{self.simple_line}\n")
        self.get_env_variable = (
            input("Enter the name of variable you want to update: ").strip().upper()
        )
        if os.getenv(self.get_env_variable):
            self.get_variable_value = input(
                "Now enter the values for variable: "
            ).strip()
            # Update variable value
            os.environ[self.get_env_variable] = self.get_variable_value
            print("Variable Updated Successfully")
        else:
            print("FAILURE! This variabe is not found for update")

    def delete_env_variable(self):
        """
        Delete an existing environment variable after confirmation.
        """
        print(f"{self.simple_line}\nDelete environment varable{self.simple_line}\n")
        self.get_env_variable = input("Enter Variable name to delete: ").strip().upper()
        if os.getenv(self.get_env_variable):
            print(f"WARNNING... Do yo want to Delete Variable.")
            self.opinion = (
                input(f"Press NO for Not! or any letter for Yes: ").strip().lower()
            )
            # Delete variable if user confirms
            if not self.opinion.lower() == "no":
                del os.environ[self.get_env_variable]
                print("Varible deleted successfully")
        else:
            print("Variable not found to delete")


def main():
    """
    Main driver function for running the environment variable viewer program.
    Continuously prompts for actions until user chooses to exit.
    """
    viewer = Env_viewer(None, None, None)
    while True:
        slected_option = viewer.get_option()
        if slected_option == 1:
            viewer.view_env_variables()
        elif slected_option == 2:
            viewer.search_env_variable()
        elif slected_option == 3:
            viewer.add_new_variable()
        elif slected_option == 4:
            viewer.update_env_variable()
        elif slected_option == 5:
            viewer.delete_env_variable()
        elif slected_option == 6:
            viewer.export_variables_to_file()
        elif slected_option == 7:
            print("Exiting Program....")
            print("GOOD LUCK ")
            break


if __name__ == "__main__":
    main()  # Run the program if this file is executed directly
