import shutil
from pathlib import Path

print(Path.cwd())
file_path = Path('files') / 'data.txt'
print(file_path.resolve())
print(Path.home())

notes_file = Path('notes.txt')
if notes_file.exists():
    print('הקובץ קיים')
else:
    notes_file.touch()
    notes_file.write_text('זהו קובץ חדש שנוצר ע"י pathlib', encoding='utf-8')
print(notes_file.read_text(encoding='utf-8'))

doc_path = Path('documents/reports/annual_report.pdf')
print(doc_path.name)
print(doc_path.stem)
print(doc_path.suffix)
print(doc_path.parent)
print(list(doc_path.parents))
print("הקובץ לא חייב להיות קיים כדי לבצע את הפעולות האלו")

folder_count = 0
file_count = 0
for item in Path.cwd().iterdir():
    if item.is_dir():
        print(f'[Folder] {item.name}')
        folder_count += 1
    elif item.is_file():
        print(f'[File] {item.name}')
        file_count += 1
print(folder_count)
print(file_count)

print(len(list(Path.cwd().glob('*.py'))))
print(len(list(Path.cwd().glob('*.txt'))))

project_root = Path('my_project')
for folder in ['src', 'tests', 'docs', 'data']:
    (project_root / folder).mkdir(parents=True, exist_ok=True)
(project_root / 'README.md').touch()

backup_dir = Path('backup')
backup_dir.mkdir(exist_ok=True)
for py_file in Path.cwd().glob('*.py'):
    shutil.copy(py_file, backup_dir / py_file.name)
    print(f'Copied {py_file.name}')

max_size = 0
max_file = None
total_size = 0
for f in [x for x in Path.cwd().iterdir() if x.is_file()]:
    size = f.stat().st_size
    print(f'{f.name}: {size}')
    total_size += size
    if size > max_size:
        max_size = size
        max_file = f
print(max_file.name)
print(total_size)

ext_counts = {}
for f in [x for x in Path.cwd().iterdir() if x.is_file()]:
    ext_counts[f.suffix] = ext_counts.get(f.suffix, 0) + 1
print(ext_counts)
print(max(ext_counts, key=ext_counts.get))

def file_manager():
    while True:
        choice = input("1:List, 2:Search, 3:Create Folder, 4:Delete, 5:Rename, 6:Exit: ")
        if choice == '1':
            for item in Path.cwd().iterdir():
                print(item.name)
        elif choice == '2':
            ext = input("Extension: ")
            for item in Path.cwd().glob(f'*{ext}'):
                print(item.name)
        elif choice == '3':
            Path(input("Name: ")).mkdir(exist_ok=True)
        elif choice == '4':
            p = Path(input("Name: "))
            if p.exists() and p.is_file(): p.unlink()
        elif choice == '5':
            p = Path(input("Old Name: "))
            if p.exists(): p.rename(input("New Name: "))
        elif choice == '6':
            break

file_manager()