Param(
    [parameter(Mandatory=$false,HelpMessage="Set python executable")] $python, 
    [parameter(Mandatory=$false,HelpMessage="Set virtual env name")] $venv_name
    )

if ($null -eq $python)
{
    $python="python"
}

if ($null -eq $venv_name)
{
    $venv_name=".win_env"
}

&"$python" -m venv "$venv_name"
if($?)
{
    Write-Host "Python virtual environment created with success"
}
else
{
    Write-Host "Error creating the python virtual environment"
    exit
}
&".\$venv_name\Scripts\activate"
if($?)
{
    Write-Host "Python virtual environment activated with success"
}
else
{
    Write-Host "Error activating the python virtual environment"
    exit
}
python -m pip install --upgrade pip
if($?)
{
    Write-Host "Pip upgraded with success"
}
else
{
    Write-Host "Error upgrading pip"
    exit
}
pip install wheel
if($?)
{
    Write-Host "Wheel installed with success"
}
else
{
    Write-Host "Error installing wheel"
    exit
}
pip install pyinstaller
if($?)
{
    Write-Host "pyinstalled installed with success"
}
else
{
    Write-Host "Error installing pyinstaller"
    exit
}
pip install -e .
if($?)
{
    Write-Host "Module installed with success"
}
else
{
    Write-Host "Error installing the module"
    exit
}

Write-Host "Done!"
Write-Host "type: 'python main.py' to launch the application"
