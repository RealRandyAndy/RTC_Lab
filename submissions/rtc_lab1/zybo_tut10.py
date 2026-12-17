# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 90
$comment  Search for the $comment string
"""

import os
from pathlib import Path
from tokenize import open as open_python_source

print('Current Working Directory:', os.getcwd())
comments = []
indexed_scripts = []

#  TODO:
#     change the code such that only the first occurrence of $comment is found!
#     because this fails for particularly THIS python script
#
for path in sorted(Path('.').glob('*.py')):
    if not path.is_file():
        continue
    comment = None
    index = None
    with open_python_source(str(path)) as source:
        for line in source:
            fields = line.strip().lstrip('#').split(None, 1)
            if len(fields) != 2:
                continue
            tag, value = fields
            if tag == '$comment' and comment is None:
                comment = value
            elif tag == '$list' and index is None and value.isdigit():
                index = int(value)
            if comment is not None and index is not None:
                break
    if comment is not None:
        comments.append((path.name, comment))
    if index is not None:
        indexed_scripts.append((index, path.name, comment or ''))

print('\nPython scripts with a comment:')
for name, comment in comments:
    print(name, comment)

print('\nPython scripts with a list index:')
for index, name, comment in sorted(indexed_scripts):
    print('{}\t{}\t{}'.format(name, index, comment))
