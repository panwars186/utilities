from pathlib import Path


def create_items(base_path: Path):
    while True:
        item = input(f"create inside : {base_path} - folder (f) or file(file) of back (b)").strip().lower()
        if item == 'b':
            return

        if item == 'f':
            folder_name = input(f"enter folder name :").strip()
            folder_path = base_path / folder_name
            folder_path.mkdir(exist_ok=True)
            print(f"folder created : {folder_path}")

            create_items(folder_path)

        elif item == 'file':
            file_name = input(f"Enter file name").strip()
            file_path = base_path / file_name
            file_path.touch()
            print(f"file created : {file_path}")

        else:
            print("Invalid option. Please enter 'f' for folder, 'file' for file, or 'b' to go back.")

def create_project():
    project_name = input(f"Enter the project name: ".strip())
    project_path = Path(project_name)

    project_path.mkdir(parents=True, exist_ok=True)
    print("f\n Project root create : {project_path}")

    create_items(project_path)
    print(f"\n project structure created successfully under {project_path}")


if __name__ =="__main__":
    create_project()