#Make the Gaps
#C:\Users\Dan\Downloads\Python codes\Text files

import os, re, shutil
from pathlib import Path
import pyinputplus as pyip

searched_folder = pyip.inputStr(prompt = \
                                'Enter absolute path of searched folder\n')

searched_file = pyip.inputStr(prompt = \
                                'Enter the name of the file\n')

os.unlink(Path(searched_folder) / searched_file)
