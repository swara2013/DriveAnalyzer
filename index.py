from pathlib import Path

# Set the directory path ('.' means current directory)
def listDir(dir) :
  dir_path = Path(dir)
  # List all files and folders
  for item in dir_path.iterdir():
    print(item.name)

def main() : listDir('.')

if __name__ == "__main__":
    main()
