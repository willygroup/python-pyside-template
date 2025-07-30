# My Project
Description


## Updating sub modules
```bash
$ git submodule init
$ git submodule update
$ git submodule update --init --recursive
```


## Python Environment
### Linux
#### To create the python envirnoment:
```bash
$ source ./scripts/create_python_venv_linux.sh
```

#### To activate the python environment
```bash
$ source .linux_env/bin/activate
```
or
```bash
$ source scripts/activate_linux_venv.sh
```

#### To deactivate the python environment
```bash
$ deactivate
```

#### Run the program
After the python env activation
```bash
$ python main.py
```

### Windows Powershell
#### To create the python envirnoment:
```shell
$ .\scripts\create_python_venv_win.sh
```

#### To activate the python environment
```shell
$ .\scripts\activate_win_venv.ps1
```

#### To deactivate the python environment
```shell
$ deactivate
```

#### Run the program
After the python env activation
```shell
$ python main.py
```

#### Create a Windows executable
# TODO check on this

## Edit my-app.spec file with changing the app name, and other stuff


## Launch the following script that with the power of pyinstaller will try to create the executable file
```shell
$ .\scripts\create_exe.ps1
```

## Once that a working dist/<appname>/<appname>.exe file is created you can launch the script
```shell
$ .\scripts\compile_installforge.py
```

## Software Requirements
 - python 
 - pip python module
 - venv python module


# How to use `MyProject`

## TODO

## Start the application with a different language in linux
 ```bash
 $ LANG=it_IT.UTF-8 python main.py
 $ LANG=en_US.UTF-8 python main.py 
 ```

## Translate you application

### Create and update .po files with a script
You can use the script 'create_translation_files.ps1' that update or create the .po files, then you can use poedit to translate and create the .mo files
or you can create and update the files manually following the steps below.

### Create .po translation file
 ```bash 
 $ xgettext $(git ls-files '*.py') 
 ```
 This will create a `messages.po` file in the root directory (if there are any message to translate).

 Copy it in the language directory `files/locale/<LANG>/LC_MESSAGES`

### Translate
Now you can use a software like poedit to edit the localization file: https://poedit.net/

### Create .mo translation file from .po
 ```bash
 $ msgfmt files/locale/<LANG>/LC_MESSAGES/messages.po -o files/locale/<LANG>/LC_MESSAGES/main.mo
 ```

 Example:
 ```bash
 $ msgfmt files/locale/it_IT/LC_MESSAGES/messages.po -o files/locale/it_IT/LC_MESSAGES/main.mo
 ```

