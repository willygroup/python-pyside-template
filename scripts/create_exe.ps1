python .\scripts\githash_on_pyproject_toml.py
if($?)
{
    Write-Host "pyproject.toml updated with success"
}
else
{
    Write-Host "Error updating pyproject.toml"
    exit
}
# pip install -e .
# if($?)
# {
#     Write-Host "Moduled installed with success"
# }
# else
# {
#     Write-Host "Error installing module"
#     exit
# }
pyinstaller.exe my-app.spec
if($?)
{
    Write-Host "executable created with success"
}
else
{
    Write-Host "Error creating executable"
    exit
}
# python .\scripts\githash_on_pyproject_toml.py --revert
# if($?)
# {
#     Write-Host "pyproject.toml reverted with success"
# }
# else
# {
#     Write-Host "Error reverting pyproject.toml"
#     exit
# }