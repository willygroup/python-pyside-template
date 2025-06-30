Param([parameter(Mandatory=$false,
   HelpMessage="Set python executable")]
   $python)

if ($python -eq $null)
{
    $python="python"
}

&"$python" -m venv .win_env && &".\.win_env\Scripts\activate" && python -m pip install --upgrade pip && pip install wheel && pip install -r requirements.txt && pip install pyinstaller

if($?)
{
    Write-Host "Done!"
    Write-Host "type: 'python main.py' to launch the application"
}
else {
    Write-Host "Something went wrong!"
}