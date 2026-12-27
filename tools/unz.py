import zipfile,sys
z=zipfile.ZipFile(sys.argv[1]); z.extractall(sys.argv[2]); print(sys.argv[1], len(z.namelist()))
