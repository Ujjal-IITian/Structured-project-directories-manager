# 📂 Structured Project Directory Generator

A Python utility that automates the creation of multiple project directories by duplicating a base directory and renaming each copy according to user-defined parameters.

This tool is particularly useful for technical and research workflows where multiple project directories need to be generated from a common template.

---

## ✨ Features

* Duplicate an entire project directory while preserving its structure.
* Generate multiple project folders in a single execution.
* Customize the folder name prefix.
* Append user-defined values to folder names.
* Reduce repetitive manual work and minimize errors.
* Beginner-friendly Python automation project.

---

## 📥 Inputs

The program prompts the user for:

* **Parent directory path**
* **Source (base) folder name**
* **New folder name prefix**
* **Values to append to the folder names**

### Example

```text
Parent Directory:
D:\Projects

Base Folder:
BaseCase

Folder Prefix:
Case_

Values:
0.1 0.2 0.3 0.4
```

---

## 📤 Output

Generated folders:

```text
Projects/
│
├── BaseCase/
├── Case_0.1/
├── Case_0.2/
├── Case_0.3/
└── Case_0.4/
```

Each generated folder contains an exact copy of the original directory structure.

---

## 🛠️ Technologies Used

* Python
* shutil
* os
* File and directory handling

---

## 🚀 Why I Built This

While learning Python, I wanted to build projects that solve practical problems instead of just practicing syntax.

This project was created to automate repetitive directory management tasks that commonly arise in engineering and technical workflows.

Besides improving my understanding of Python, it also showed me how a few lines of code can significantly reduce repetitive manual work.

---

## 📚 Learning Outcomes

Through this project, I learned about:

* Directory operations
* Recursive folder copying
* User input handling
* Python's `shutil` module
* Automation of repetitive tasks
* Writing reusable utility scripts

---

## 🔮 Future Improvements

* Graphical User Interface (GUI)
* Support for custom naming patterns
* Preview before generating folders
* Automatic logging of generated directories
* Cross-platform executable
* Error handling for duplicate folder names

---

## ▶️ How to Run

```bash
python main.py
```

Follow the prompts displayed in the terminal.

---

## 📄 License

This project is shared for learning purposes. Feel free to use or modify it for your own projects.
