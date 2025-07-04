#! /usr/bin/env python
# pylint: disable=invalid-name, missing-module-docstring ,broad-exception-caught

import os

if __name__ == "__main__":

    dirname = os.path.split(os.path.dirname(os.path.abspath(__file__)))[0]
    appName = str(input('App name: '))
    appName = appName.replace(' ', '-')
    company = str(input('Company name: '))
    website = str(input('WebSite: '))
    filename = os.path.join(dirname, appName+".spec")
    setup_exe = os.path.join(dirname, "dist", appName, "setup.exe")
    app_exe = os.path.join(dirname, "dist", appName, appName+".exe")
    internal_directory = os.path.join(dirname, "dist", appName, "_internal")

    destination_file = os.path.join(dirname, appName+".ifp")

    content = None

    with open(
            os.path.join(dirname, 'scripts', 'template.ifp'),
            mode='r',
            encoding='utf-8') as template:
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
                print(
                    f"Create the {appName} InstallForge config file:\n{destination_file}")
            except (Exception, ) as e:
                print(e)
