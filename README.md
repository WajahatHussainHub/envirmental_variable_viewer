# Environment Variable Viewer

![Python](https://img.shields.io/badge/Python-3.x-blue.svg) 
![License](https://img.shields.io/badge/License-Open%20Source-green.svg) 
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

A Python CLI application to **view, search, add, update, delete, and export** environment variables on your system.

---

## Features

- **View all environment variables**  
- **Search a specific variable**  
- **Add a new variable**  
- **Update an existing variable**  
- **Delete a variable**  
- **Export variables to a `.txt` file**  
- **Simple text-based menu interface**

---

## Usage

1. **Run the script:**

   ```bash
   python your_script_name.py
   ```

2. **Choose an option (1–7) from the menu:**
   - `1`: View all environment variables  
   - `2`: Search a variable by name  
   - `3`: Add a new variable  
   - `4`: Update an existing variable  
   - `5`: Delete a variable  
   - `6`: Export all variables to a file  
   - `7`: Exit program  

---

## Example Output

```
==============================
ENVIRONMENT VARIABLE VIEWER
==============================
1. View all environment variables
2. Search a variable
3. Add new variable
4. Update a variable
5. Delete a variable
6. Export variables to files
7. Exit
```

---

## How It Works (Flow)

```
+-------------------+
|  Start Program    |
+-------------------+
          |
          v
+-------------------+
| Display Menu (1-7)|
+-------------------+
          |
          v
+-------------------------------+
| User selects an option        |
+-------------------------------+
          |
    +-----+-----+---------------------+--------------------+--------------------+----------------+
    |           |                     |                    |                    |                |
    v           v                     v                    v                    v                v
View Env   Search Env           Add New Env          Update Env          Delete Env       Export Env
Variables  Variable             Variable            Variable            Variable         Variables
    |           |                     |                    |                    |                |
    +-----------+---------------------+--------------------+--------------------+----------------+
                                    |
                                    v
                          +-------------------+
                          | Exit (Option 7)  |
                          +-------------------+
                                    |
                                    v
                          +-------------------+
                          |  End Program     |
                          +-------------------+
```

---

## Requirements

- Python 3.x
- Works on Windows, Linux, and macOS

---

## Notes

- Environment variables modified using `os.environ` **affect only the current process** and its child processes.  
  They won’t persist after you close the program unless set permanently using OS-specific methods.
- Use the export feature to create a backup of your environment variables.

---

## Author

**Wajahat Hussain**

---

## License

This project is open-source and available for modification and distribution.
