import pathlib, shutil; src=pathlib.Path(__file__).with_name('entry.txt'); out=pathlib.Path('/output'); out.mkdir(exist_ok=True); shutil.copy(src,out/'entry.txt'); print(src.read_text())
