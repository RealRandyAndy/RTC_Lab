# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021 

@author: Net
$list 40
$comment  Get Current Working Directory and list of files
"""
import os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

d = os.listdir()
print('Type of os.listdir() is:',type(d))
print('----Content of os.listdir() is:\n',d)
print('------------------------------------')

file_list = []  # create empty list
for file in os.listdir():
    if os.path.isfile(file) and file.endswith(".py"):    # only consider python files
         file_list.append(file) # append element to list

#--printout file list,  enumeration also yields the list index
for i,file in enumerate(file_list):
    print('{:4d}\t{}'.format(i,file))

# TODO:
#    1)  add and print an extra list that contains all NON-Python files!
non_python_files = sorted(file for file in d if os.path.isfile(file) and not file.endswith('.py'))
print('Non-Python files:', non_python_files)
