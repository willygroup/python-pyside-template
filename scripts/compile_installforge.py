#! /usr/bin/env python

import os

dirname = os.path.split(os.path.dirname(os.path.abspath(__file__)))[0]
app_name = str(input('App name: '))
app_name = app_name.replace(' ', '-')
company = str(input('Company name: '))
website = str(input('WebSite: '))
filename = os.path.join(dirname, app_name+".spec")
setup_exe = os.path.join(dirname, "dist", app_name, "setup.exe")
app_exe = os.path.join(dirname, "dist", app_name, app_name+".exe")
internal_directory = os.path.join(dirname, "dist", app_name, "_internal")

destination_file = os.path.join(dirname, app_name+".ifp")

content = None

with open(os.path.join(dirname, 'scripts', 'template.ifp'), mode='r', encoding='utf-8') as template:
    try:
        content = template.read()
        content = content.replace('###COMPANY###', company)
        content = content.replace('###WEBSITE###', website)
        content = content.replace('###SETUP.EXE###', setup_exe)
        content = content.replace('###APP.EXE###', app_exe)
        content = content.replace('###_INTERNAL###', internal_directory)

    except (Exception, ) as e:
        print(e)

if content:
    with open(destination_file, mode='w', encoding='utf-8') as d_file:
        try:
            d_file.write(content)
            print('#####################################')
            print('Done!')
            print("Create the {} InstallForge config file:\n{}".format(
                app_name, destination_file))
        except (Exception, ) as e:
            print(e)
